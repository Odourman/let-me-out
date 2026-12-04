"""F43 real cold boot/input and native-pixel speed/pose/Fire oracle."""
import argparse,hashlib,sys,json,os
from pathlib import Path
from collections import Counter
from time import monotonic
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'rom/fullgame'))
from capture import Session,BIN,record
from replay import peek
from aperture_audit import native_picture,TV
from pixels import YELLOW,colored,expected_mask
from f43_oracle import player_mask43,pose
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('out',type=Path);p.add_argument('--ddr',action='store_true');a=p.parse_args()
a.out.mkdir(parents=True,exist_ok=True);out=a.out.resolve();rom=a.rom.resolve();new=os.environ.get('LMO_F43')=='1'
dirs={'R':(1,0,8),'L':(-1,0,4),'D':(0,1,2),'U':(0,-1,1),'RU':(1,-1,9),'LD':(-1,1,6),'RD':(1,1,10),'LU':(-1,-1,5)}
keys={'R':'RIGHT','L':'LEFT','U':'UP','D':'DOWN'}
seen=set();counts=Counter();poses=Counter();frame=0
def state(s):
 v=peek(s,[0x80,0x81,0x82,0x83,0x84,0x85,0x86,0x87,0x88,0x9a,0xa9,0xac,0xba,0xb3,0xa4])
 return dict(zip(('x','y','aim','pressed','shot','bx','by','direction','hunt','moved','mode','lives','room','done','life5'),v))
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
 input_for(s,fire=True);q=step(s);assert q['mode']==0 and q['lives']==3,q
 input_for(s);return step(s)
def snap(s,old,label):
 global frame
 frame+=1
 f=out/(label+'.png');s.command('SCREENSHOT '+str(f))
 m=TV.fullmatch(s.command('TV FRAME').decode());yellow=colored(native_picture(f,(int(m[1]),int(m[2]))),YELLOW)
 player=expected_mask(player_mask43(old['aim'],old['pressed'],old['moved']),old['x'],old['y']+13)
 shot={(old['bx'],old['by']+13)} if old['shot'] else set()
 missing=player-yellow;extra=yellow-player-shot
 pn=pose(old['aim'],old['pressed'],old['moved']) if new else 'baseline'
 record('pixel',label=label,pose=pn,state=old,missing=len(missing),extra=len(extra),shot_visible=len(shot&yellow))
 assert not missing and not extra and shot<=yellow,(label,old,sorted(missing),sorted(extra),shot-yellow)
 poses[pn]+=1
 if new and pn in ('run0','run1'):counts['walk_pose_'+pn+('_left' if old['aim']&4 else '_right')]+=1
record('identity',sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),f43=new,controller_only=not a.ddr)
if a.ddr:
 # Fault injection is intentionally separate, not claimed as real hardware.
 with Session([str(BIN),'HEADLESS',str(rom)],'ddr-injection',session_limit=180) as s:
  q=boot(s,24)
  s.command('POKE 0x0281 0xf0')
  before=peek(s,[0x280,0x281,0x283,0x0c])
  input_for(s,'R');old=q;q=step(s)
  after=peek(s,[0x280,0x281,0x283,0x0c])
  record('ddr_injection',before=before,after=after,old=old,new=q,delta=[q['x']-old['x'],q['y']-old['y']],scope='synthetic RIOT register fault')
 returncode=0
else:
 for wait in [24,127,211,53,89,173,29,101,313,509,777,911,1223,37,41,43]:
  if len(seen)==4:break
  with Session([str(BIN),'HEADLESS',str(rom)],'move-'+str(wait),session_limit=240) as s:
   q=boot(s,wait);room=q['room']
   if room in seen:continue
   seen.add(room)
   for d,(dx,dy,aim) in dirs.items():
    input_for(s,d)
    for i in range(8):
     old=q;q=step(s)
     assert (q['x']-old['x'],q['y']-old['y'])==(dx,dy),(room,d,i,old,q)
     assert q['room']==room and q['lives']==3 and not q['done'] and q['life5']==0,q
     counts['move']+=1
     record('motion',room=room,direction=d,dx=dx,dy=dy,i=i,before=old,after=q)
     snap(s,old,f'room{room}-{d}-{i}')
    input_for(s)
    for j in range(2):
     old=q;q=step(s)
     assert (q['x'],q['y'])==(old['x'],old['y']) and (q['aim']&15)==aim,(old,q)
     counts['neutral']+=1
     snap(s,old,f'room{room}-{d}-neutral{j}')
   input_for(s,'L')
   for i in range(12):
    old=q;q=step(s)
    assert q['x']==max(4,old['x']-1) and q['y']==old['y'],q
    snap(s,old,f'room{room}-wall{i}')
    counts['wall']+=1
   input_for(s)
   s.command('PANEL HOLD RESET');q=step(s);s.command('PANEL RELEASE RESET');q=step(s)
   assert q['mode']==0 and q['lives']==3 and q['x']==12 and q['y']==82,q
   counts['reset']+=1
 assert seen==set(range(4)),seen
 # Isolated real cold sessions for all directions. Aim can change while a
 # projectile is in flight; its direction must remain stable.
 for j,(d,(dx,dy,aim)) in enumerate(dirs.items()):
  with Session([str(BIN),'HEADLESS',str(rom)],'fire-'+d,session_limit=240) as s:
   q=boot(s,[29,53,24,211][j%4]);room=q['room']
   input_for(s,d,True);old=q;q=step(s)
   assert (q['x'],q['y'])==(old['x'],old['y']) and q['shot']==1 and q['direction']==aim and q['pressed'],(d,old,q)
   counts['fire_direction']+=1
   record('first_fire',direction=d,state=q)
   old=q;q=step(s);snap(s,old,'fire-'+d)
   if q['shot']:
    assert q['direction']==aim,(d,q)
   input_for(s,'D' if dy!=1 else 'U',True);target=2 if dy!=1 else 1
   origin=(q['x'],q['y']);vanished=not q['shot'];repeat=False
   for i in range(180):
    old=q;q=step(s)
    assert (q['x'],q['y'])==origin and not q['done'] and q['lives']==3,(d,i,q)
    assert q['aim']&15==target,q
    if old['shot'] and q['shot']:assert q['direction']==old['direction'],(old,q)
    if not q['shot']:vanished=True
    if vanished and q['shot']:
     assert new and q['direction']==target,(old,q)
     counts['auto_repeat']+=1;repeat=True;snap(s,old,'auto-repeat-'+d);break
    if vanished and not new and i>3:break
   assert vanished and (repeat==new),(d,vanished,repeat)
   input_for(s,'R');old=q;q=step(s)
   assert (q['x']-old['x'],q['y']-old['y'])==(1,0) and not q['pressed'],(d,old,q)
   counts['release_immediate']+=1
   record('release',direction=d,old=old,new=q)
 record('behavior_summary',rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),rooms=sorted(seen),counts=dict(counts),poses=dict(poses),status='PASS')
