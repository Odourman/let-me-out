import sys,random,re,json,os
from pathlib import Path
from time import monotonic
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'rom/fullgame'))
from capture import Session,BIN,record
from door_trial import controller
from replay import peek
rom=Path(sys.argv[1]).resolve();seed=int(sys.argv[2]);target=int(sys.argv[3]);rng=random.Random(seed)
syms={}
for b in ['video','logic','map-service','room-video']:
 syms[b]={p[0]:int(p[1],16) for l in (rom.parent/(b+'.sym')).read_text().splitlines() if len(p:=l.split())>=2 and re.fullmatch('[0-9a-f]{4}',p[1])}
romdata=rom.read_bytes()
def inputs(s,i):
 if i%9==0:
  controller(s,rng.choice(['LEFT','RIGHT','UP','DOWN',None]));s.command('STICK LEFT FIRE' if rng.random()<.25 else 'STICK LEFT NOFIRE')
 if i%9==2:s.command('STICK LEFT NOFIRE')
 if i%1800==1799:s.command('PANEL HOLD RESET')
 if i%1800==0 and i>0:s.command('PANEL RELEASE RESET')
with Session([str(BIN),'HEADLESS',str(rom)],'witness',session_limit=650) as s:
 s.receive(monotonic()+30)
 for i in range(target-2):inputs(s,i);s.command('STEP FRAME')
 for i in range(target-2,target):
  inputs(s,i)
  s.command('CLEAR BREAKS');fr=int(re.search(r'FR=(\d+)',s.command('TV').decode())[1]);s.command(f'BREAK FR {fr+1}')
  points={}
  for bank,labels in [('video',['Frame','WaitBlank','BottomBorder','Overscan']),('logic',['HudRow4']),('map-service',['LogicUpdate','ArcadeUpdate','Gameplay','TryMove','HitBox','NpcOverlapLoop','TryAnother','Touch','FinishEvents','SkipUpdate'])]:
   for label in labels:
    if label in syms[bank]:points.setdefault(syms[bank][label],[]).append((bank,label))
  for pc in points:s.command(f'BREAK PC 0x{pc:04x}')
  for k in range(500):
   r=s.command('RUN').decode();tv=s.command('TV').decode();cpu=s.command('CPU').decode();cur=int(re.search(r'FR=(\d+)',tv)[1]);pc=int(re.search(r'PC=([0-9a-f]+)',cpu,re.I)[1],16)
   if cur>fr:break
   actual=bytes(peek(s,range(pc,pc+6)));matches=[]
   for bank,label in points.get(pc,[]):
    n=['video','logic','map-service','room-video'].index(bank)
    if actual==romdata[n*4096+(pc&4095):n*4096+(pc&4095)+6] or (bank=='video' and actual==romdata[3*4096+(pc&4095):3*4096+(pc&4095)+6]):matches.append(label)
   if matches:
    timer=s.command('RIOT TIMER').decode();record('point',step=i+1,labels=matches,tv=tv,cpu=cpu,timer=timer)
    if 'ArcadeUpdate' in matches:record('state',step=i+1,ram=peek(s,range(0x80,0x100)))
   # avoid repeated loop PC breakpoint: clear just that breakpoint by rebuilding remaining set, retain other key locations; for repeats skip only repeated polling and bottom rows
   if any(x in matches for x in ('WaitBlank','BottomBorder','Overscan')):
    points.pop(pc,None);s.command('CLEAR BREAKS');s.command(f'BREAK FR {fr+1}');[s.command(f'BREAK PC 0x{p:04x}') for p in points]
  else:raise RuntimeError('break loop limit')
  s.command('CLEAR BREAKS');record('observed',step=i+1,total=s.command('TV FRAME').decode(),tv=tv)
