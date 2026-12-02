"""Independent HEALTH native event fixtures. Initial RAM injection, not natural play."""
import os,sys,re,json,hashlib
from pathlib import Path
from time import monotonic
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'rom/fullgame'))
from capture import Session,BIN,record
from replay import peek
from door_trial import controller
rom=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]).resolve();out.mkdir(parents=True,exist_ok=True)
expect_hash=os.environ.get('HEALTH_EXPECT_HASH','dc5953da936719b98f941f01c24d02463a18d071d9c59ca1157dab3f09d36edd')
assert hashlib.sha256(rom.read_bytes()).hexdigest()==expect_hash
CNEG=os.environ.get('HEALTH_C_NEGATIVE')=='1'
cases=[]
base={0x80:12,0x81:82,0xa9:0,0xac:1,0xba:0,0xb3:0,0x88:1,0x84:0,0xaa:0,0xab:0,0xe0:0,0xe1:0,0xe2:0,0xe3:0,0xaf:0,0xae:0,0xb2:0,0xa6:1,0xc8:0,0xcf:0,0xd6:0,**{0xa0+i:0 for i in range(5)}}
def add(name,patch,buttons,expected,follow=None,note='injected state; real input'):
 cases.append((name,patch,buttons,expected,follow,note))
add('fresh-key-K1',{0xa0:1,0x91:12,0x96:82},[],(0,1,1,0), (50,1,2,0))
for score in (0,450):
 for lives in (1,2,3):
  st=f'{score:06d}'
  add(f'fatal-arrival-{score}-{lives}',{0xa0:255,0x91:20,0x96:82,0xaf:1,0xb0:20,0xb1:82,0xac:lives,0xaa:score&255,0xab:score>>8,0xe0:int(st[4:6],16),0xe1:int(st[2:4],16),0xe2:int(st[:2],16),0xc8:int(st[4:6],16),0xcf:int(st[2:4],16),0xd6:int(st[:2],16)},['RIGHT'],(score,lives-1,1,2),note='valid nonoverlapping initial player/NPC; joystick creates contact')
add('ordinary-pickup',{0xaf:1,0xb0:20,0xb1:82,0x88:0},['RIGHT'],(50,1,2,0),(50,1,2,0))
add('fresh-key-and-death',{0xa0:1,0x91:12,0x96:82,0xa2:255,0x93:20,0x98:82},['RIGHT'],(0,0,1,2))
for room in range(4):
 bottom=room&1;py=167 if bottom else 1;ny=160 if bottom else 8;direct='DOWN' if bottom else 'UP'
 common={0xba:room,0x80:74,0x81:py,0xaf:2,0xb2:1,0x91:74,0x96:ny,0xa6:4,0xac:3}
 add(f'exit-normal-{room}',common,[direct],(100,3,2,1))
 add(f'exit-lethal-{room}',dict(common,**{})|{0xa0:255},[direct],(0,2,2,2),note='boundary injection: bottom NPC y160 is outside legal walkable 8x9 box; top contact already exists before crossing')
 shot={0x84:1,0x85:74,0x86:159 if bottom else 11,0x87:2 if bottom else 1}
 add(f'exit-killed-contact-{room}',common|{0xa0:255}|shot,[direct],(100,3,2,1),note='boundary injection, not a natural route')
 add(f'exit-kill-other-hunter-{room}',common|{0xa0:255,0xa1:255,0x92:81,0x97:ny}|shot,[direct],(0,2,2,2),note='artificial simultaneous boundary actors; killed actor safe, surviving actor lethal')
 add(f'unlock-lethal-{room}',common|{0x81:159 if bottom else 8,0xb2:0,0xa0:255,0x96:159 if bottom else 8},[direct],(0,2,2,2))
 add(f'unlock-normal-{room}',common|{0x81:159 if bottom else 8,0xb2:0},[direct],(0,3,2,0))
add('exit175',{0xba:0,0x80:74,0x81:1,0xaf:2,0xb2:1,0xac:3,**{0xa0+i:255 for i in range(5)}},['UP'],(175,3,2,1))
if CNEG:cases=[x for x in cases if x[0]=='fresh-key-K1' or x[0].startswith('fatal-arrival') or x[0]=='exit175']
def state(s):
 v=peek(s,[0xaa,0xab,0xac,0xaf,0xb3,0xb2,0xa9,0xc8,0xcf,0xd6,0xf6])
 return [v[0]+256*v[1],*v[2:]]
results=[];maximum=0
for name,patch,buttons,expected,follow,note in cases:
 with Session([str(BIN),'HEADLESS',str(rom)],name,session_limit=90) as s:
  s.receive(monotonic()+30)
  for _ in range(24):s.command('STEP FRAME')
  s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME');controller(s,None)
  fixture=base|patch
  for a,v in fixture.items():s.command(f'POKE 0x{a:04x} 0x{v:02x}')
  for button in buttons:s.command('STICK LEFT '+button)
  before=state(s);sp=int(re.search(r'SP=([0-9a-f]+)',s.command('CPU').decode(),re.I)[1],16)
  minimum=sp;fr=int(re.search(r'FR=(\d+)',s.command('TV').decode())[1])
  while True:
   s.command('CLEAR BREAKS');s.command(f'BREAK FR {fr+1}')
   for limit in (minimum-1,minimum-2):s.command(f'BREAK SP 0x{limit:02x}')
   msg=s.command('RUN').decode();cpu=s.command('CPU').decode();tv=s.command('TV').decode()
   if 'SP->' in msg:
    minimum=int(re.search(r'SP=([0-9a-f]+)',cpu,re.I)[1],16)
    record('stack_low',case=name,minimum=minimum,depth=255-minimum,cpu=cpu,tv=tv,timer=s.command('RIOT TIMER').decode())
    assert minimum>=0xf6
   if int(re.search(r'FR=(\d+)',tv)[1])>fr:break
   assert 'SP->' in msg
  s.command('CLEAR BREAKS')
  actual=state(s);tv=s.command('TV FRAME').decode();maximum=max(maximum,255-minimum)
  assert 'total: 262' in tv,(name,tv)
  is_core=name=='fresh-key-K1' or name.startswith('fatal-arrival')
  if CNEG and is_core:
   assert actual[:4]!=list(expected),(name,'negative C unexpectedly repaired',actual)
  elif not CNEG:
   assert actual[:4]==list(expected),(name,actual,expected)
   if 'unlock-lethal' in name:assert actual[4]==0,(name,actual)
   if 'unlock-normal' in name:assert actual[4]==1,(name,actual)
   if name.startswith('fatal-arrival'):assert actual[6:9]==before[6:9],(name,'BEST changed',before,actual)
   assert actual[2]!=3,(name,'transient fresh key escaped',actual)
  record('health_case',case=name,before=before,actual=actual,expected=list(expected),maximum_depth=255-minimum,tv=tv,note=note,fixture={hex(k):v for k,v in fixture.items()})
  s.command(f'SCREENSHOT {out/(name+".png")}')
  if follow and not CNEG:
   controller(s,None);s.command('STEP FRAME');later=state(s);assert later[:4]==list(follow),(name,later,follow)
   s.command('STEP FRAME');twice=state(s);assert twice[0]==later[0],(name,'duplicate reward',later,twice)
   record('followup',case=name,later=later,twice=twice)
  results.append(dict(case=name,actual=actual,expected=expected,depth=255-minimum))
(out/'summary.json').write_text(json.dumps(dict(negative_control=CNEG,cases=results,max_observed_stack=maximum),indent=2))
record('health_summary',negative_control=CNEG,cases=len(results),max_observed_stack=maximum,status='negative baseline reproduced' if CNEG else 'directed PASS')
