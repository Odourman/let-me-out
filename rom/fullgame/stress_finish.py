import sys,json,random,hashlib,os
from pathlib import Path
from time import monotonic
from collections import Counter
from capture import Session,BIN,record
from door_trial import controller
from replay import peek
rom=Path(sys.argv[1]).resolve();seed=int(sys.argv[2]);rng=random.Random(seed);hist=Counter();active=0;bad=[];resets=0
record('identity',sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),seed=seed,intended=10000)
with Session([str(BIN),'HEADLESS',str(rom)],'health-recovered-stress',session_limit=600) as s:
 s.receive(monotonic()+30)
 for i in range(10000):
  if i%9==0:
   controller(s,rng.choice(['LEFT','RIGHT','UP','DOWN',None]));s.command('STICK LEFT FIRE' if rng.random()<.25 else 'STICK LEFT NOFIRE')
  if i%9==2:s.command('STICK LEFT NOFIRE')
  if i%1800==1799:s.command('PANEL HOLD RESET');resets+=1
  if i%1800==0 and i>0:s.command('PANEL RELEASE RESET')
  s.command('STEP FRAME')
  if i<23:continue
  total=int(s.command('TV FRAME').decode().strip().split('total: ')[1]);hist[total]+=1
  lives,room,done=peek(s,[0xac,0xba,0xb3])
  if lives and not done:active+=1
  if os.environ.get('LMO_FOUR')=='1':
   carrier,quota,life5=peek(s,[0xae,0xa6,0xa4]);assert carrier<4 and quota<=4 and life5==0,(i,carrier,quota,life5)
  if total!=262:bad.append([i+1,total]);break
 record('stress_summary',completed=i+1,intended=10000,hist=dict(hist),bad=bad,active=active,resets=resets)
