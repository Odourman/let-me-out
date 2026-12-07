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
 poke(s,{0xa9:0,0xba:room,0x80:x,0x81:y,0x84:0,0x88:0,0x83:0,0xaf:0,0xb2:0,0xb3:0,0xac:3,0xa0:0,0xa1:0,0xa2:0,0xa3:0,0xa4:0,0xf7:0,0xaa:100,0xab:0})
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
 lo,hi,b0,b1,b2,lives,gate,preview=peek(s,[0xaa,0xab,0xe0,0xe1,0xe2,0xac,0xe3,0xa4])
 return lo+256*hi,10000*int(f'{b2:02x}')+100*int(f'{b1:02x}')+int(f'{b0:02x}')+int(f'{preview:02x}'),lives,gate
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
record('identity',sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),variant=a.variant)
door_frames=0;bad=Counter();scores=0;kills=0;pickups=0
with Session([str(BIN),'HEADLESS',str(rom)],'f46-rules',session_limit=1200) as s:
 boot(s)
 for room,rows in enumerate(maps):
  edge=room&1;y=159 if edge else 8;d='D' if edge else 'U'
  # Exact outer playfield under varied locked/open, player pose, shot and death.
  for unlocked in (0,1):
   for state_name in ('stand','walk','shot','death','assist'):
    fixture(s,room,74,y)
    poke(s,{0xaf:2 if unlocked else 0,0xb2:unlocked})
    if state_name=='walk':poke(s,{0x9a:1,0x82:8})
    if state_name=='shot':poke(s,{0x84:1,0x85:74,0x86:y+4,0x87:8})
    if state_name=='death':poke(s,{0xac:0,0xb3:26})
    if state_name=='assist':
     p=next((x,yy) for yy in range(25,120) for x in range(8,145) if walkable(rows,(x,yy)))
     poke(s,{0xa0:255,0x91:p[0],0x96:p[1],0x9b:0})
    for i in range(8 if state_name!='death' or a.variant else 8):
     step(s,'door-raster');m,e=pic(s,f'door-{room}-{unlocked}-{state_name}-{i}',room,unlocked,i in (0,7));door_frames+=1;bad['missing']+=m;bad['extra']+=e
  if not a.variant:continue
  # Each score case contains actual collision kills, key drop/pickup and physical exit.
  places=[]
  for yy in range(30,145,5):
   for xx in range(12,145,5):
    if walkable(rows,(xx,yy)) and all(abs(xx-x)>=14 or abs(yy-z)>=14 for x,z in places):places.append((xx,yy))
    if len(places)==4:break
   if len(places)==4:break
  assert len(places)==4
  for survivors in range(4):
   for initial in (0,7,490,65500):
    fixture(s,room,74,y);scorefixture(s,initial)
    dead=4-survivors;carrier=(dead-1 if initial&1 else 0)
    dct={0xae:carrier,0xa6:1,0xaf:0,0x88:0,0xf7:128|int(f'{min(60,65535-initial):02}',16)}
    for i,(xx,yy) in enumerate(places):dct.update({0x91+i:xx,0x96+i:yy,0x9b+i:0,0xa0+i:255})
    poke(s,dct)
    for i in range(dead):
     xx,yy=peek(s,[0x91+i,0x96+i])
     poke(s,{0x84:1,0x85:xx,0x86:yy+3,0x87:8})
     q=step(s,'kill');assert q[12+i]==24 and readscore(s)[:2]==(initial,initial),(room,survivors,initial,i,q,readscore(s))
     kills+=1
    for _ in range(24):step(s,'wait-drop')
    assert peek(s,[0xaf])==[1]
    kx,ky=peek(s,[0xb0,0xb1]);poke(s,{0x80:kx,0x81:ky})
    q=step(s,'pickup');assert peek(s,[0xaf])==[2] and readscore(s)[:2]==(initial,min(65535,initial+(60 if survivors==3 else 0))),(q,readscore(s))
    pickups+=1
    poke(s,{0x80:74,0x81:y})
    input_for(s,d)
    q=step(s,'unlock');assert peek(s,[0xb2,0xb3])==[1,0] and readscore(s)[:2]==(initial,min(65535,initial+(60 if survivors==3 else 0))),q
    for _ in range(12):
     q=step(s,'physical-exit')
     if q[11]==1:break
    assert q[11]==1,q
    expected=min(65535,initial+60*survivors);actual=readscore(s)
    assert actual[:2]==(expected,expected),(room,survivors,initial,expected,actual)
    assert actual[2]==3+expected//500-initial//500,(initial,expected,actual)
    assert peek(s,[0xc8,0xcf,0xd6])==[int(f'{expected:06d}'[4:],16),int(f'{expected:06d}'[2:4],16),int(f'{expected:06d}'[:2],16)]
    input_for(s);step(s,'next-room');assert readscore(s)[:2]==(expected,expected)
    record('score_case',room=room,survivors=survivors,initial=initial,expected=expected,actual=actual,carrier=carrier)
    scores+=1
record('f46_rules_summary',variant=a.variant,door_frames=door_frames,missing=bad['missing'],extra=bad['extra'],score_cases=scores,kills=kills,pickups=pickups)
if a.variant:assert not bad['missing'] and not bad['extra'],bad
