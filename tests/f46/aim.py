"""F4.4 native Gopher directed fixtures + cold boot input traces.
No RAM-injected aim or direction on launch cases. POKE only for directed
room/actor/anchor initial conditions and in-flight collision fixtures.
"""
import argparse,hashlib,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'rom/fullgame'))
from pathlib import Path
from time import monotonic
from capture import BIN,Session,record
from replay import peek
from map_bank import load_maps
from build import ROOT,HERE
from prove_progression import walkable
p=argparse.ArgumentParser()
p.add_argument('rom',type=Path);p.add_argument('variant',type=int);p.add_argument('out',type=Path);a=p.parse_args()
a.out.mkdir(parents=True,exist_ok=False)
rom=a.rom.resolve();speed=2 if a.variant else 1
dirs={'R':(1,0,8,7,2),'L':(-1,0,4,0,2),'U':(0,-1,1,6,0),'D':(0,1,2,6,8),'RU':(1,-1,9,7,0),'RD':(1,1,10,7,8),'LU':(-1,-1,5,0,0),'LD':(-1,1,6,0,8)}
names={'R':'RIGHT','L':'LEFT','U':'UP','D':'DOWN'}
maps=list(load_maps(ROOT,HERE).values())
def solid(rows,x,y):return not(0<=x<160 and 0<=y<176) or rows[y//8][x//4]=='#'
def poke(s,data):
 for k,v in data.items():s.command(f'POKE 0x{k:04x} 0x{v:02x}')
def input_for(s,d='',fire=False,fire_first=False):
 firecmd='STICK LEFT '+('FIRE' if fire else 'NOFIRE')
 if fire_first:s.command(firecmd)
 for k,v in names.items():s.command('STICK LEFT '+('' if k in d else 'NO')+v)
 if not fire_first:s.command(firecmd)
def state(s):return peek(s,[0x80,0x81,0x82,0x83,0x84,0x85,0x86,0x87,0x88,0xba,0xac,0xb3,0xa0,0xa1,0xa2,0xa3,0xaa,0xab])
def step(s,label):
 old=state(s);s.command('STEP FRAME');new=state(s)
 tv=s.command('TV FRAME').decode();assert 'total: 262' in tv,(label,tv)
 record('f44_frame',label=label,before=old,after=new,scanlines=262)
 return new
def fixture(s,room,x,y):
 input_for(s)
 poke(s,{0xa9:0,0xba:room,0x80:x,0x81:y,0x84:0,0x88:0,0x83:0,0xaf:0,0xb2:0,0xb3:0,0xac:3,0xa0:0,0xa1:0,0xa2:0,0xa3:0,0xa4:0,0xaa:100,0xab:0})
 # Install map pointer via one real update before directed inputs.
 step(s,'fixture')

record('identity',sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),variant=a.variant)
launches=walls=targets=neutral=contradict=0;flights=[];deltas=[]
with Session([str(BIN),'HEADLESS',str(rom)],'f46-aim',session_limit=720) as s:
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
 for room,rows in enumerate(maps):
  for d,(dx,dy,code,ox,oy) in dirs.items():
   pos=next(((x,y) for y in range(12,150) for x in range(8,145) if walkable(rows,(x,y)) and all(not solid(rows,x+ox+i*dx,y+oy+i*dy) for i in range(0,10))),None)
   assert pos,(room,d)
   x,y=pos
   for firefirst in (False,True):
    fixture(s,room,x,y)
    # Fire pressed while truly neutral: no shot/pose/Hunt, then valid chord.
    input_for(s,'',True,fire_first=True)
    q=step(s,'neutral-first');assert q[:2]==[x,y] and q[3]==q[4]==q[8]==0,q
    neutral+=1
    input_for(s,d,True,fire_first=firefirst)
    z=step(s,'direction-fire');assert z[:2]==[x,y] and z[2]&15==code and z[4]==1 and z[7]==code,z
    n=(z[5]-x-ox)*dx if dx else (z[6]-y-oy)*dy
    assert n in ((2,3) if a.variant==1 else (3,)),(room,d,n,z)
    assert z[5:7]==[x+ox+n*dx,y+oy+n*dy],z
    # neutral Fire while old shot remains active, no new aim/pose.
    input_for(s,'',True);q=step(s,'neutral-existing')
    k=(q[5]-z[5])*dx if dx else (q[6]-z[6])*dy
    assert q[:2]==z[:2] and q[3]==0 and q[4] and q[7]==code,(z,q)
    assert k in ((2,3) if a.variant==1 else (3,)) and (a.variant==2 or n+k==5),(n,k,q)
    assert q[5:7]==[z[5]+k*dx,z[6]+k*dy],(z,q)
    deltas.extend((n,k));launches+=1
    while q[4]:q=step(s,'neutral-flight')
    q=step(s,'neutral-after-impact');assert not q[4] and not q[3],q
    input_for(s,d,True);q=step(s,'direction-refire');assert q[4] and q[7]==code,q
   for bad in ('RL','UD','RLU','RLD','RUD','LUD','RLUD'):
    fixture(s,room,x,y);input_for(s,bad,True);raw=peek(s,[0x280])[0];q=step(s,'contradictory')
    bits=(raw^255)>>4
    if bits in (0,3,7,11,12,13,14,15):assert not q[4] and not q[8] and not q[3],(bad,bits,q);contradict+=1
    else:record('emulator_normalized_opposites',requested=bad,actual_bits=bits,state=q)
   # Compare full ray flight with same starting anchor, retain intermediate wall hit.
   fixture(s,room,x,y)
   distance=next(i for i in range(1,181) if solid(rows,x+ox+i*dx,y+oy+i*dy))
   input_for(s,d,True);q=step(s,'flight');n=1
   input_for(s,'',False)
   while q[4]:
    q=step(s,'flight-continue');n+=1
    assert n<=180
   assert q[5:7]==[x+ox+distance*dx,y+oy+distance*dy],(room,d,q,distance)
   flights.append(dict(room=room,dir=d,wall_distance=distance,updates=n))
   pos=next(((x,y) for y in range(9,166) for x in range(1,159) if not solid(rows,x,y) and solid(rows,x+dx,y+dy)),None)
   assert pos
   fixture(s,room,12,82);x,y=pos
   poke(s,{0x84:1,0x85:x,0x86:y,0x87:code})
   q=step(s,'wall-first');assert q[4]==0 and q[5:7]==[x+dx,y+dy],q
   walls+=1
   def target_case():
    for ty in range(12,150):
     for tx in range(25,145):
      if not walkable(rows,(tx,ty)):continue
      ix=tx if dx>=0 else tx+7;iy=ty if dy>=0 else ty+8;sx,sy=ix-dx,iy-dy
      if not solid(rows,sx,sy) and not solid(rows,ix,iy):return tx,ty,sx,sy,ix,iy
   tx,ty,sx,sy,ix,iy=target_case()
   fixture(s,room,12,82)
   poke(s,{0xa0:255,0x91:tx,0x96:ty,0x9b:0,0xae:1,0x84:1,0x85:sx,0x86:sy,0x87:code})
   q=step(s,'target-first');assert q[4]==0 and q[5:7]==[ix,iy] and q[12]==24 and q[16]+256*q[17]==100,q
   targets+=1
record('f46_aim_summary',variant=a.variant,launches=launches,neutral=neutral,contradictory=contradict,first_wall=walls,first_target=targets,deltas=deltas,flights=flights)
