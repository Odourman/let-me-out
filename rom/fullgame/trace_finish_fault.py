import sys,random,re
from pathlib import Path
from time import monotonic
from capture import BIN,Session,record
from door_trial import controller
from replay import peek
from phase import symbols,stop_at
root=Path(sys.argv[1]);seed=int(sys.argv[2]);target=int(sys.argv[3]);rng=random.Random(seed)
with Session([str(BIN),'HEADLESS',str(root/'let-me-out.bin')],'fault-trace',session_limit=180) as s:
 s.receive(monotonic()+30)
 for i in range(target-1):
  if i%9==0:
   controller(s,rng.choice(['LEFT','RIGHT','UP','DOWN',None]));s.command('STICK LEFT FIRE' if rng.random()<.25 else 'STICK LEFT NOFIRE')
  if i%9==2:s.command('STICK LEFT NOFIRE')
  if i%1800==1799:s.command('PANEL HOLD RESET')
  if i%1800==0 and i>0:s.command('PANEL RELEASE RESET')
  s.command('STEP FRAME')
 i=target-1
 if i%9==0:
  controller(s,rng.choice(['LEFT','RIGHT','UP','DOWN',None]));s.command('STICK LEFT FIRE' if rng.random()<.25 else 'STICK LEFT NOFIRE')
 if i%9==2:s.command('STICK LEFT NOFIRE')
 if i%1800==1799:s.command('PANEL HOLD RESET')
 if i%1800==0 and i>0:s.command('PANEL RELEASE RESET')
 print('BEFORE',peek(s,range(0x80,0xb4)),flush=True)
 video=symbols(root/'video.sym');logic=symbols(root/'map-service.sym');hud=symbols(root/'logic.sym')
 for tbl,n in [(video,'WaitBlank'),(video,'TopBorder'),(video,'FirstLineSync'),(video,'BottomBorder'),(hud,'HudStart'),(logic,'LogicUpdate'),(logic,'SkipUpdate'),(video,'Overscan'),(video,'Frame')]:
  try:print('STAGE',n,stop_at(s,tbl[n]),s.command('RIOT TIMER').decode(),flush=True)
  except Exception as e: print('err',n,e);break
