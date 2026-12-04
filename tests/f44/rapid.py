"""F4.4 native Gopher directed fixtures + cold boot input traces.
No RAM-injected aim or direction on launch cases. POKE only for directed
room/actor/anchor initial conditions and in-flight collision fixtures.
"""
import argparse,hashlib,sys,math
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
record('identity',sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),variant=a.variant,speed=speed)
def opposite(d):return ''.join({'R':'L','L':'R','U':'D','D':'U'}[c] for c in d)
def ray(rows,x,y,d):
 dx,dy,_,ox,oy=dirs[d]
 return next(i for i in range(1,181) if solid(rows,x+ox+i*dx,y+oy+i*dy))
def input_snapshot(s,label):
 record('input_registers',label=label,raw=s.command('PEEK 0x0280 0x000c').decode())
flights=[];skew=[];grazes=0;muzzles=[]
with Session([str(BIN),'HEADLESS',str(rom)],'f44-rapid-aim',session_limit=720) as s:
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
 for room,rows in enumerate(maps):
  for d,(dx,dy,code,ox,oy) in dirs.items():
   rev=opposite(d);rdx,rdy,rc,rx,ry=dirs[rev]
   pos=next(((x,y) for y in range(14,150) for x in range(10,145)
    if walkable(rows,(x,y)) and walkable(rows,(x+rdx,y+rdy)) and walkable(rows,(x+dx,y+dy))
    and all(not solid(rows,x+ox+i*dx,y+oy+i*dy) and not solid(rows,x+rx+i*rdx,y+ry+i*rdy) for i in range(0,9))
    and ray(rows,x,y,d)<=60),None)
   assert pos,(room,d)
   x,y=pos
   # Direction-first at a full frame boundary, actual movement then Fire.
   fixture(s,room,x,y);input_for(s,d)
   q=step(s,'direction-first');assert q[:2]==[x+dx,y+dy] and q[2]&15==code,q
   input_for(s,d,True);input_snapshot(s,'direction-before-fire')
   z=step(s,'direction-first-fire');assert z[4]==1 and z[7]==code,z
   # Same anchor for matched measured flight and re-fire.
   fixture(s,room,x,y);dist=ray(rows,x,y,d)
   input_for(s,d,True);input_snapshot(s,'same-frame')
   q=step(s,'flight-first');assert q[4] and q[7]==code,q
   input_for(s,rev,True);n=1
   while q[4]:
    old=q;q=step(s,'flight-held-reverse');n+=1
    assert q[:2]==[x,y] and q[2]&15==rc and q[7]==code,(old,q)
    assert n<=180,(room,d,n)
   assert n==math.ceil(dist/speed) and q[5:7]==[x+ox+dist*dx,y+oy+dist*dy],(room,d,dist,n,q)
   q=step(s,'refire-latest-aim')
   assert q[4] and q[7]==rc and q[:2]==[x,y],(room,d,q)
   flights.append(dict(room=room,dir=d,wall_distance=dist,flight_updates=n,refire_updates=1))
   # Fire-first neutral with 1 or 2 whole-frame skew. This is intentionally a
   # stale *first* launch, not an in-flight turn or wrong direction mapping.
   for delay in (1,2):
    fixture(s,room,x,y);input_for(s,rev);q=step(s,'establish-prior-aim')
    assert q[2]&15==rc,q
    input_for(s,'',True,fire_first=True);input_snapshot(s,'fire-before-direction')
    z=step(s,'fire-first-neutral');assert not z[4] and z[3]==2,z
    for _ in range(delay-1):
     z=step(s,'fire-first-skew');assert z[4] and z[7]==rc,z
    input_for(s,d,True);q=step(s,'direction-after-fire')
    assert q[2]&15==code and q[4] and q[7]==(code if delay==1 else rc),(room,d,delay,q)
    skew.append(dict(room=room,dir=d,skew=delay,launched=q[7],requested=code))
   # One-frame neutral tap is not swallowed; movement on release is immediate.
   fixture(s,room,x,y);input_for(s,rev);z=step(s,'tap-prior-aim')
   input_for(s,'',True);q=step(s,'tap-pressed');assert not q[4] and q[3]==2,q
   input_for(s,d,False);q=step(s,'tap-release-move');assert q[:2]==[x,y] and q[4] and q[7]==code and q[3]==0,(room,d,q)
   # A diagonal can graze an 8x9 corner at just the intermediate point.
   if dx and dy:
    case=None
    for ty in range(12,150):
     for tx in range(25,145):
      if not walkable(rows,(tx,ty)):continue
      ix=tx+7 if dx>0 else tx;iy=ty if dy>0 else ty+8
      sx,sy=ix-dx,iy-dy
      if all(not solid(rows,xx,yy) for xx,yy in ((sx,sy),(ix,iy),(ix+dx,iy+dy))):
       case=(tx,ty,sx,sy,ix,iy);break
     if case:break
    assert case
    tx,ty,sx,sy,ix,iy=case
    fixture(s,room,12,82);poke(s,{0xa0:255,0x91:tx,0x96:ty,0x9b:0,0xae:1,0x84:1,0x85:sx,0x86:sy,0x87:code})
    q=step(s,'grazing-corner')
    assert q[4]==0 and q[5:7]==[ix,iy] and q[12]==24 and q[16]+256*q[17]==70,(room,d,q)
    grazes+=1
   # Near-contact muzzle-only hit: legal overlapping actor box contains the
   # actual muzzle, but both following points are outside. Label as POKE fixture.
   mx,my=x+ox,y+oy
   case=next(((tx,ty) for tx in range(max(0,mx-7),min(153,mx+1)) for ty in range(max(8,my-8),min(160,my+1))
    if walkable(rows,(tx,ty)) and not (tx<=mx+dx<tx+8 and ty<=my+dy<ty+9)),None)
   if case:
    fixture(s,room,x,y);tx,ty=case
    poke(s,{0xa0:255,0x91:tx,0x96:ty,0x9b:0,0xae:1})
    input_for(s,d,True);q=step(s,'muzzle-only')
    hit=q[12]==24
    assert hit==(a.variant>=2),(room,d,case,q)
    muzzles.append(dict(room=room,dir=d,hit=hit,lives=q[10],score=q[16]+256*q[17]))
record('rapid_summary',variant=a.variant,flights=flights,skews=skew,diagonal_graze=grazes,muzzles=muzzles)
