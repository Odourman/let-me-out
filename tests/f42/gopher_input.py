"""Cold boot, controller-only, input/response oracle. Never POKE or set CPU/RAM."""
import argparse,hashlib,json,sys
from pathlib import Path
from time import monotonic
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'rom/fullgame'))
from capture import BIN,Session,record
from replay import peek
from aperture_audit import TV,native_picture
from pixels import YELLOW,colored,expected_mask
from animation_oracle import player_mask
p=argparse.ArgumentParser()
p.add_argument('rom',type=Path);p.add_argument('out',type=Path);p.add_argument('trace',type=Path)
a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
rom=a.rom.resolve();out=a.out.resolve()
digest=hashlib.sha256(rom.read_bytes()).hexdigest()
dirs={'R':(1,0,8),'L':(-1,0,4),'D':(0,1,2),'U':(0,-1,1),'RU':(1,-1,9),'LD':(-1,1,6),'RD':(1,1,10),'LU':(-1,-1,5)}
keys={'R':'RIGHT','L':'LEFT','U':'UP','D':'DOWN'}
seen=set();counts=Counter()
def state(s):
 v=peek(s,[0x80,0x81,0x82,0x83,0x84,0x85,0x86,0x87,0x88,0xa9,0xac,0xba,0xb3,0xa4,0xaa,0xab])
 return dict(zip(('x','y','aim','pressed','shot','bx','by','direction','hunt','mode','lives','room','done','life5','scorelo','scorehi'),v))
def input_for(s,d='',fire=False,port='LEFT'):
 for k,n in keys.items():s.command('STICK '+port+' '+('' if k in d else 'NO')+n)
 s.command('STICK '+port+' '+('FIRE' if fire else 'NOFIRE'))
def step(s,check=True):
 s.command('STEP FRAME')
 m=TV.fullmatch(s.command('TV FRAME').decode());assert m
 if check:assert int(m[3])==262,m.groups()
 return state(s)
def boot(s,n):
 s.receive(monotonic()+30)
 for _ in range(n):step(s,False)
 q=state(s);assert q['mode']==128 and q['lives']==3,q
 return q
def snap(s,name,q=None):
 f=out/(name+'.png');s.command('SCREENSHOT '+str(f))
 if q is not None:
  m=TV.fullmatch(s.command('TV FRAME').decode())
  yellow=colored(native_picture(f,(int(m[1]),int(m[2]))),YELLOW)
  expected=expected_mask(player_mask(q['aim']),q['x'],q['y']+13)
  assert expected<=yellow,(name,q,expected-yellow)
 return f
def port_read(s,label):
 # PEEK is debugger inspection, not injected input or CPU-read trace.
 vals=peek(s,[0x280,0x281,0x282,0x283,0x0c,0x0d])
 record('port_peek',label=label,values=vals)
record('identity',sha256=digest,controller_only=True)
for wait in [24,127,211,53,89,173,29,101,313,509,777,911,1223,37,41,43]:
 if len(seen)==4:break
 with Session([str(BIN),'HEADLESS',str(rom)],'cold-'+str(wait),session_limit=180) as s:
  q=boot(s,wait);port_read(s,'title-neutral')
  # Right joystick is intentionally ignored by single-player canon.
  input_for(s,'R',True,'RIGHT')
  for _ in range(3):q=step(s)
  assert q['mode']==128,q
  port_read(s,'right-fire');input_for(s,port='RIGHT');step(s)
  input_for(s,fire=True);port_read(s,'left-fire');q=step(s)
  assert q['mode']==0 and q['lives']==3 and q['life5']==0,q
  room=q['room'];input_for(s);q=step(s)
  if room in seen:continue
  seen.add(room);record('menu_start',room=room,wait=wait,state=q)
  snap(s,f'room{room}-start')
  # closed route from natural spawn; exact one-pixel deltas including diagonals.
  for d,(dx,dy,aim) in dirs.items():
   input_for(s,d)
   for i in range(4):
    old=q;q=step(s)
    assert (q['x']-old['x'],q['y']-old['y'])==(dx,dy),(room,d,i,old,q)
    assert q['room']==room and q['lives']==3 and not q['done'],q
    counts['direction']+=1
    record('motion',room=room,direction=d,before=old,after=q)
   port_read(s,d)
   input_for(s);old=q;q=step(s)
   assert (q['x'],q['y'])==(old['x'],old['y']),(old,q)
   counts['neutral']+=1
   snap(s,f'room{room}-{d}')
  # SELECT has no menu selection in this game. Do not invent a function.
  s.command('PANEL HOLD SELECT');old=q;q=step(s);s.command('PANEL RELEASE SELECT')
  assert q['mode']==old['mode'] and q['room']==old['room'] and q['lives']==old['lives'],q
  counts['select_noop']+=1
  # Fire + direction freezes movement by original rules; shot follows aim.
  input_for(s,'R',True);old=q;q=step(s)
  assert (q['x'],q['y'])==(old['x'],old['y']) and q['pressed']==1 and q['shot']==1 and q['direction']==8 and q['hunt']!=0,(old,q)
  record('fire',room=room,before=old,after=q);counts['fire']+=1
  q=step(s);assert q['shot']==1 and q['bx']>old['x']+3,q
  snap(s,f'room{room}-fire')
  # Hold through projectile disappearance: must not auto-fire again.
  for j in range(180):
   old=q;q=step(s)
   if q['room']!=room or q['lives']!=3 or q['done']:break
   assert (q['x'],q['y'])==(old['x'],old['y']),q
   if not q['shot']:
    for k in range(3):
     q=step(s)
     assert not q['shot'],q
    counts['held_no_repeat']+=1
    input_for(s);q=step(s);assert q['pressed']==0,q
    input_for(s,'R',True);old=q;q=step(s)
    assert q['shot']==1 and q['direction']==8,(old,q)
    counts['repress']+=1
    break
  assert counts['held_no_repeat']==len(seen) and counts['repress']==len(seen),(room,counts)
  input_for(s);s.command('PANEL HOLD RESET');q=step(s);s.command('PANEL RELEASE RESET');q=step(s)
  assert q['mode']==0 and q['lives']==3 and q['scorelo']==0 and q['scorehi']==0,q
  counts['reset']+=1
assert seen==set(range(4)),seen
# Replay prior real key-blind joystick session from clean boot through natural gameover.
with Session([str(BIN),'HEADLESS',str(rom)],'natural-gameover-restart',session_limit=480) as s:
 s.receive(monotonic()+30);n=0;rooms=set();ended=False
 for line in a.trace.open():
  if not line.startswith('{'):continue
  v=json.loads(line)
  if v.get('event')!='tx':continue
  cmd=bytes.fromhex(v['hex']).decode().rstrip('\x04')
  if cmd.startswith('STICK LEFT '):s.command(cmd)
  elif cmd=='STEP FRAME':
   q=step(s,n>0);n+=1
   if q['mode']<128:rooms.add(q['room'])
   if not q['lives'] and q['mode']<128:
    ended=True;break
 assert ended and rooms==set(range(4)),(ended,rooms,q)
 input_for(s);q=step(s);snap(s,'natural-gameover')
 input_for(s,fire=True);q=step(s)
 assert q['mode']==0 and q['lives']==3 and q['scorelo']==0 and q['scorehi']==0,q
 counts['gameover_restart']+=1
 record('gameover_restart',frames=n,rooms=sorted(rooms),after=q)
record('input_summary',rom_sha256=digest,rooms=sorted(seen),counts=dict(counts),status='PASS')
