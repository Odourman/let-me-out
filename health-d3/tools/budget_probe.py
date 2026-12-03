"""Frozen-ROM endpoint measurements; no instruction or timer patches."""
import sys,random,re,json,hashlib
from pathlib import Path
from time import monotonic
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'rom/fullgame'))
from capture import Session,BIN,record
from door_trial import controller
from replay import peek
rom=Path(sys.argv[1]).resolve();seed=int(sys.argv[2]);count=int(sys.argv[3]);rng=random.Random(seed)
sy={p[0]:int(p[1],16) for l in (rom.parent/'video.sym').read_text().splitlines() if len(p:=l.split())>=2 and re.fullmatch('[0-9a-f]{4}',p[1])};data=rom.read_bytes();rows=[];bad=[]
record('identity',sha256=hashlib.sha256(data).hexdigest(),seed=seed,steps=count)
with Session([str(BIN),'HEADLESS',str(rom)],'budget',session_limit=1000) as s:
 s.receive(monotonic()+30)
 for i in range(count):
  if i%9==0:
   controller(s,rng.choice(['LEFT','RIGHT','UP','DOWN',None]));s.command('STICK LEFT FIRE' if rng.random()<.25 else 'STICK LEFT NOFIRE')
  if i%9==2:s.command('STICK LEFT NOFIRE')
  if i%1800==1799:s.command('PANEL HOLD RESET')
  if i%1800==0 and i>0:s.command('PANEL RELEASE RESET')
  sample=i>=40 and (i%10==0 or seed==777 and (3740<i<3790 or 9300<i<9370) or seed==911 and 3850<i<3910 or seed==313 and 3860<i<3920 or seed==101 and 5620<i<5680 or seed==1223 and 8100<i<8150)
  if not sample:s.command('STEP FRAME');continue
  fr=int(re.search(r'FR=(\d+)',s.command('TV').decode())[1]);s.command(f'BREAK FR {fr+1}')
  pending={sy[k]:k for k in ('WaitBlank','Overscan')}
  for pc in pending:s.command(f'BREAK PC 0x{pc:04x}')
  for _ in range(50):
   s.command('RUN');tv=s.command('TV').decode();cpu=s.command('CPU').decode()
   if int(re.search(r'FR=(\d+)',tv)[1])>fr:break
   pc=int(re.search(r'PC=([0-9a-f]+)',cpu,re.I)[1],16)
   if pc in pending:
    actual=bytes(peek(s,range(pc,pc+6)));off=pc&4095
    if actual not in (data[off:off+6],data[12288+off:12288+off+6]):continue
    timer=s.command('RIOT TIMER').decode();m=re.search(r'INTIM=0x([\da-f]+) remn=0x([\da-f]+).*TIMINT=(\w+)',timer,re.I);assert m,timer
    val,rem=int(m[1],16),int(m[2],16);expired=m[3]=='true';row=dict(seed=seed,step=i+1,phase=pending[pc],tv=tv,cpu=cpu,timer=timer,until_zero=(val-1)*64+rem if val else 0,until_underflow=val*64+rem,expired=expired,ram=peek(s,range(0x80,0xc0)))
    record('budget_point',**row);rows.append(row);del pending[pc]
    s.command('CLEAR BREAKS');s.command(f'BREAK FR {fr+1}')
    for p in pending:s.command(f'BREAK PC 0x{p:04x}')
  else:raise RuntimeError('break loop limit')
  s.command('CLEAR BREAKS');total=s.command('TV FRAME').decode()
  if 'total: 262' not in total:bad.append([i+1,total]);break
record('budget_summary',samples=len(rows),completed=i+1,bad=bad,minima={p:min((r['until_zero'] for r in rows if r['phase']==p and not r['expired']),default=None) for p in ('WaitBlank','Overscan')},expired=sum(r['expired'] for r in rows))
