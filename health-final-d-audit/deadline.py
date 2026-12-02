import sys,random,re,json,hashlib
from pathlib import Path
from time import monotonic
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'rom/fullgame'))
from capture import Session,BIN,record
from door_trial import controller
from phase import symbols
from replay import peek
rom=Path(sys.argv[1]).resolve();sy=symbols(rom.parent/'video.sym');pc=int(sy['Overscan'],16);rng=random.Random(911);target=3882
def inputs(s,i):
 if i%9==0:
  controller(s,rng.choice(['LEFT','RIGHT','UP','DOWN',None]));s.command('STICK LEFT FIRE' if rng.random()<.25 else 'STICK LEFT NOFIRE')
 if i%9==2:s.command('STICK LEFT NOFIRE')
 if i%1800==1799:s.command('PANEL HOLD RESET')
 if i%1800==0 and i>0:s.command('PANEL RELEASE RESET')
with Session([str(BIN),'HEADLESS',str(rom)],'HEALTH-911-deadline',session_limit=360) as s:
 s.receive(monotonic()+30)
 for i in range(target-1):inputs(s,i);s.command('STEP FRAME')
 inputs(s,target-1)
 s.command(f'BREAK PC 0x{pc:04x}')
 expected=list(rom.read_bytes()[pc-0xf000:pc-0xf000+8])
 for k in range(500):
  reply=s.command('RUN').decode();tv=s.command('TV').decode();sl=int(re.search(r'SL=(\d+)',tv)[1])
  if sl>=240:
   actual=peek(s,range(pc,pc+8))
   if actual!=expected:continue
   t=s.command('RIOT TIMER').decode();record('deadline_witness',target=target,tv=tv,cpu=s.command('CPU').decode(),timer=t,ROM_bytes=actual,video_bank_bytes=expected)
   assert 'TIMINT=false' in t,t
   assert int(re.search(r'INTIM=0x([0-9a-f]+)',t,re.I)[1],16)<0x80,t
   break
 else:raise AssertionError('No bank-validated late overscan point')
 s.command('CLEAR BREAKS');s.command('STEP FRAME');v=s.command('TV FRAME').decode();assert 'total: 262' in v,v
 record('deadline_summary',target=target,raster=v,status='bounded PASS')
