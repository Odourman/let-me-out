import re,sys
from pathlib import Path
from time import monotonic
from capture import BIN,Session,record
from phase import symbols,stop_at
from replay import peek
r=Path(sys.argv[1]);v=symbols(r/'video.sym');l=symbols(r/'logic.sym');g=symbols(r/'map-service.sym')
with Session([str(BIN),'HEADLESS',str(r/'let-me-out.bin')],'scanline-probe',session_limit=180) as s:
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
 for _ in range(2):s.command('STEP FRAME')
 tv=stop_at(s,v['TopBorder']);print('TRACE', 'TopBorder',tv,s.command('CPU').decode().strip())
 names={v[n]:n for n in ('TopBorder','FirstLineSync','SyncLine','PlainSync','SetupSync','SetupSync0','PrimeSync','BottomBorder')}
 for addr in names:s.command(f'BREAK PC 0x{addr}')
 for _ in range(190):
  rep=s.command('RUN');m=re.search(rb'break on PC->0x([0-9a-f]+)',rep)
  if not m:break
  tv=s.command('TV').decode().strip();cpu=s.command('CPU').decode().strip();print('TRACE',names[m[1].decode()],tv,cpu)
  if 'BottomBorder'==names[m[1].decode()] and 'Y=af' in cpu.lower():break
