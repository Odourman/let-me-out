"""F4.4 native Gopher directed fixtures + cold boot input traces.
No RAM-injected aim or direction on launch cases. POKE only for directed
room/actor/anchor initial conditions and in-flight collision fixtures.
"""
import argparse,hashlib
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
record('identity',sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),variant=a.variant,speed=speed)
count=0;walls=0;targets=0;natural=0
with Session([str(BIN),'HEADLESS',str(rom)],'f44-native',session_limit=720) as s:
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
 # Natural trace with no POKE. Capture response/flight without assuming target positions.
 for d in dirs:
  input_for(s,d,True,fire_first=True)
  step(s,'natural-'+d);natural+=1
 input_for(s)
 step(s,'natural-release')
 for room,rows in enumerate(maps):
  for d,(dx,dy,code,ox,oy) in dirs.items():
   pos=next(( (x,y) for y in range(12,150) for x in range(8,145)
     if walkable(rows,(x,y)) and all(not solid(rows,x+ox+i*dx,y+oy+i*dy) for i in range(0,9))),None)
   assert pos,(room,d)
   x,y=pos
   for firefirst in (False,True):
    fixture(s,room,x,y)
    input_for(s,d,True,fire_first=firefirst)
    z=step(s,'launch-%s-%s-%s'%(room,d,firefirst))
    assert z[:2]==[x,y] and z[2]&15==code and z[4]==1 and z[7]==code,z
    assert z[5:7]==[x+ox+speed*dx,y+oy+speed*dy],(room,d,z,pos)
    opposite=''.join({'R':'L','L':'R','U':'D','D':'U'}[c] for c in d)
    input_for(s,opposite,True)
    q=step(s,'held-reversal')
    assert q[:2]==z[:2] and q[7]==code and q[4]==1 and q[5:7]==[z[5]+speed*dx,z[6]+speed*dy] and q[2]&15==dirs[opposite][2],(z,q)
    s.command(f'SCREENSHOT {(a.out.resolve()/f"{room}-{d}-{int(firefirst)}.png")}')
    count+=1
   # Directed in-flight wall hit on the first substep, including diagonals.
   pos=next(((x,y) for y in range(9,166) for x in range(1,159) if not solid(rows,x,y) and solid(rows,x+dx,y+dy)),None)
   assert pos
   fixture(s,room,12,82)
   x,y=pos
   poke(s,{0x84:1,0x85:x,0x86:y,0x87:code})
   q=step(s,'wall-first')
   assert q[4]==0 and q[5:7]==[x+dx,y+dy],(room,d,pos,q)
   walls+=1
   # Directed living target at first substep, not at current projectile point.
   # Place both start and next point on open tiles; target box is an ordinary legal spawn.
   def target_case():
    for ty in range(12,150):
     for tx in range(25,145):
      if not walkable(rows,(tx,ty)):continue
      ix=tx if dx>=0 else tx+7;iy=ty if dy>=0 else ty+8
      sx,sy=ix-dx,iy-dy
      if not solid(rows,sx,sy) and not solid(rows,ix,iy):
       return tx,ty,sx,sy,ix,iy
   tx,ty,sx,sy,ix,iy=target_case()
   fixture(s,room,12,82)
   poke(s,{0xa0:255,0x91:tx,0x96:ty,0x9b:0,0xae:1,0x84:1,0x85:sx,0x86:sy,0x87:code})
   q=step(s,'target-first')
   assert q[4]==0 and q[5:7]==[ix,iy] and q[12]==24 and q[16]+256*q[17]==70,(room,d,q)
   targets+=1
record('f44_summary',variant=a.variant,controller_launches=count,first_step_wall=walls,first_step_target=targets,natural_input_frames=natural)
