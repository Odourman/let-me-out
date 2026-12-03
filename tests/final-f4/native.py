"""Four-actor count-specific physical score/exit, drop and contact fixtures."""
import sys,json,re
from pathlib import Path
from time import monotonic
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'rom/fullgame'))
from capture import Session,BIN,record
from replay import peek
from door_trial import controller
rom=Path(sys.argv[1]).resolve();sums=[]
with Session([str(BIN),'HEADLESS',str(rom)],'F4-count-rules',session_limit=300) as s:
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');controller(s,None)
 def poke(d):
  for ad,v in d.items():s.command(f'POKE 0x{ad:04x} 0x{v:02x}')
 def step():
  s.command('STEP FRAME');assert 'total: 262' in s.command('TV FRAME').decode()
 for room in range(4):
  for survivors in range(5):
   # Inject legal door-boundary state, no key needed because unlocked.
   # Actual joystick must pass; surviving NPCs kept outside contact range.
   d={0x80:72,0x81:159 if room&1 else 8,0x82:8,0x83:0,0x84:0,0x88:0,0xa6:4,0xa9:0,0xaa:0,0xab:0,0xac:3,0xba:room,0xae:0,0xaf:2,0xb2:1,0xb3:0,0xe0:0,0xe1:0,0xe2:0,0xe3:0}
   for i in range(5):
    d.update({0xa0+i:255 if i<survivors else 0,0x91+i:100,0x96+i:82+i*10,0x9b+i:0})
   poke(d);controller(s,'DOWN' if room&1 else 'UP')
   for _ in range(12):
    step()
    if peek(s,[0xb3])[0]==1:break
   lo,hi,done=peek(s,[0xaa,0xab,0xb3]);assert done==1 and lo+hi*256==100+15*survivors,(room,survivors,lo,hi,done)
   record('exit_score',room=room,survivors=survivors,score=lo+hi*256)
   controller(s,None);step()
 # Carrier death countdown/drop at actual coordinates, then physical key pickup.
 for carrier in range(4):
  d={0x80:12,0x81:82,0x82:8,0x83:0,0x84:0,0x88:0,0xa6:4,0xa9:0,0xaa:0,0xab:0,0xac:3,0xba:0,0xae:carrier,0xaf:0,0xb2:0,0xb3:0,0xe0:0,0xe1:0,0xe2:0,0xe3:0}
  for i in range(5):d.update({0xa0+i:1 if i==carrier else 0,0x91+i:12 if i==carrier else 0,0x96+i:82 if i==carrier else 0,0x9b+i:0})
  poke(d);step();key,kx,ky=peek(s,[0xaf,0xb0,0xb1]);assert (key,kx,ky)==(1,12,82),(carrier,key,kx,ky)
  assert peek(s,[0xaa,0xab])==[0,0]
  step();assert peek(s,[0xaf,0xaa])==[2,50]
  record('carrier_drop_pickup',carrier=carrier,key=[kx,ky],score=50)
record('four_rules_summary',exit_cases=20,carrier_cases=4)
