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


from collections import Counter
from aperture_audit import native_picture,TV,BLACK
from pixels import colored,BROWN
from build import DOOR_ROWS
from door_trial import controller
out=a.out.resolve()
def boot(s):
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
def readscore(s):
 lo,hi,b0,b1,b2,lives,gate=peek(s,[0xaa,0xab,0xe0,0xe1,0xe2,0xac,0xe3])
 return lo+256*hi,10000*int(f'{b2:02x}')+100*int(f'{b1:02x}')+int(f'{b0:02x}'),lives,gate
def scorefixture(s,value):
 bcd=f'{value:06d}';gate=value//500
 poke(s,{0xaa:value&255,0xab:value>>8,0xe0:int(bcd[4:],16),0xe1:int(bcd[2:4],16),0xe2:int(bcd[:2],16),0xe3:gate,0xc8:int(bcd[4:],16),0xcf:int(bcd[2:4],16),0xd6:int(bcd[:2],16)})
def stable(s,label):
 tv=TV.fullmatch(s.command('TV FRAME').decode());assert tv
 assert int(tv[3])==262,(label,tv.groups())
def pic(s,label,room,unlocked,save=False):
 b=TV.fullmatch(s.command('TV FRAME').decode());assert b and int(b[3])==262,(label,b.groups())
 path=out/('capture.png' if not save else label+'.png');s.command(f'SCREENSHOT {path}')
 rgb=native_picture(path,(int(b[1]),int(b[2])))
 want=set()
 for y in list(range(8))+list(range(168,176)):
  isdoor=(y>=168)==bool(room&1);mask=(DOOR_ROWS[y%8]&(0x0f if unlocked else 255)) if isdoor else 255
  for x in range(160):
   tile=min(x,159-x)//4
   if tile<12 or mask&(1<<(tile-12)):want.add((x,y+13))
 seen={(x,y) for x,y in colored(rgb,BROWN) if 13<=y<21 or 181<=y<189}
 missing=want-seen;extra=seen-want
 record('door_frame',label=label,room=room,unlocked=unlocked,missing=sorted(missing),extra=sorted(extra),brown=len(seen))
 # Accumulate defects; do not hide the independent score campaign.
 return len(missing),len(extra)
record('identity',sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),kind='directed-injected')
cases=0
with Session([str(BIN),'HEADLESS',str(rom)],'f461-events',session_limit=300) as s:
 boot(s)
 for room,rows in enumerate(maps):
  edge=room&1;y=159 if edge else 8;d='D' if edge else 'U'
  fixture(s,room,74,y);scorefixture(s,100)
  poke(s,{0xaf:2,0xb2:0,0x88:1,0xa0:255,0x91:74,0x96:y,0xa6:1,0xae:3})
  input_for(s,d);step(s,'death-priority-unlock')
  assert peek(s,[0xac,0xb3,0xb2,0xaf,0xaa,0xab])==[2,26,0,2,100,0]
  cases+=1
  if not edge:
   fixture(s,room,74,1);scorefixture(s,100)
   poke(s,{0xaf:2,0xb2:1,0xac:1,0x88:1,0xa0:255,0x91:74,0x96:8,0xa6:1,0xae:3})
   input_for(s,d);step(s,'death-priority-exit')
   assert peek(s,[0xac,0xb3,0xaa,0xab])==[0,26,100,0]
   cases+=1
  places=[]
  for yy in range(35,140,7):
   for xx in range(12,145,5):
    if walkable(rows,(xx,yy)) and all(abs(xx-x)>=14 or abs(yy-z)>=14 for x,z in places):places.append((xx,yy))
    if len(places)==4:break
   if len(places)==4:break
  assert len(places)==4
  for survivors in range(4):
   for initial in (0,490,65500):
    for dying in (1,12,24):
     fixture(s,room,74,167 if edge else 1);scorefixture(s,initial)
     dd={0xae:0,0xaf:2,0xb2:1,0x88:0,0xa6:4,0xa0:0}
     for i,(xx,yy) in enumerate(places):dd.update({0x91+i:xx,0x96+i:yy,0x9b+i:0,0xa0+i:0 if i==0 else (255 if i<=survivors else dying)})
     if survivors==3:
      raw=f'{min(65535,initial+60):06d}';dd.update({0xe0:int(raw[4:],16),0xe1:int(raw[2:4],16),0xe2:int(raw[:2],16),0xa4:int(f'{initial%100:02}',16)+1})
     poke(s,dd);input_for(s,d);step(s,'exit-dying-survivor')
     expected=min(65535,initial+60*survivors)
     assert peek(s,[0xb3])==[1] and readscore(s)[:2]==(expected,expected),(room,survivors,dying,initial,readscore(s))
     assert readscore(s)[2]==3+expected//500-initial//500
     input_for(s);step(s,'no-double-score');assert readscore(s)[:2]==(expected,expected)
     cases+=1
  x,y=places[0]
  for after in (False,True):
   fixture(s,room,x,y);scorefixture(s,100)
   poke(s,{0xaf:1,0xb0:x,0xb1:y,0xae:3,0xa6:4})
   if after:
    step(s,'pickup-before-death');assert peek(s,[0xaf])==[2]
   poke(s,{0x88:1,0xa0:255,0x91:x,0x96:y,0xa6:1})
   step(s,'death-priority-pickup')
   assert peek(s,[0xac,0xb3,0xaf])==[2,26,2 if after else 1]
   assert readscore(s)[:2]==(100,100)
   cases+=1
record('f461_events_summary',cases=cases,failures=0)
