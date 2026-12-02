import sys,re
from pathlib import Path
from time import monotonic
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'build-source/rom/fullgame'))
from capture import Session,BIN,record
from door_trial import controller
from replay import peek
r=Path(__file__).parent
with Session([str(BIN),'HEADLESS',str((r/'official.bin').resolve())],'HEALTH-exit-stack',session_limit=90) as s:
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 for addr,v in {0x80:74,0x81:1,0xa9:0,0xac:3,0xba:0,0xb3:0,0xaf:2,0xb2:1,0x88:0,0x84:0,0xaa:0,0xab:0,0xe0:0,0xe1:0,0xe2:0,0xe3:0}.items():s.command(f'POKE 0x{addr:04x} 0x{v:02x}')
 controller(s,'UP');tv=s.command('TV').decode();fr=int(re.search(r'FR=(\d+)',tv)[1]);s.command(f'BREAK FR {fr+1}')
 for sp in (0xf9,0xf8,0xf7,0xf6):s.command(f'BREAK SP 0x{sp:02x}')
 for i in range(20):
  ans=s.command('RUN').decode();tv=s.command('TV').decode();cpu=s.command('CPU').decode();record('stack_exit_stop',reply=ans,tv=tv,cpu=cpu,timer=s.command('RIOT TIMER').decode(),ram=peek(s,range(0xf5,0x100)))
  if int(re.search(r'FR=(\d+)',tv)[1])>fr:break
  m=re.search(r'SP=([0-9a-f]+)',cpu);sp=int(m[1],16);s.command('CLEAR BREAKS');s.command(f'BREAK FR {fr+1}')
  if sp>0xf0:
   s.command(f'BREAK SP 0x{sp-1:02x}');s.command(f'BREAK SP 0x{sp-2:02x}')
 record('exit_result',state=peek(s,[0xaa,0xab,0xb3,0xac]))
