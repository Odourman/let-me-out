"""Replay the exact natural controller trace, then start a new game with Fire."""
import sys,json,hashlib
from pathlib import Path
from time import monotonic
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'rom/fullgame'))
from capture import Session,BIN,record
from replay import peek
from aperture_audit import TV
rom=Path(sys.argv[1]).resolve();trace=Path(sys.argv[2]);out=Path(sys.argv[3]).resolve()
assert hashlib.sha256(rom.read_bytes()).hexdigest()=='502e5607a1c22f882d99ed3d8d2410eeb012e6be836274dee2c8654b00713aaf'
with Session([str(BIN),'HEADLESS',str(rom)],'refined-natural-restart',session_limit=720) as s:
 s.receive(monotonic()+30);n=0
 for line in trace.open():
  if not line.startswith('{'):continue
  row=json.loads(line)
  if row.get('event')!='tx':continue
  cmd=bytes.fromhex(row['hex']).decode().rstrip('\x04')
  if cmd.startswith('STICK LEFT '):s.command(cmd)
  elif cmd=='STEP FRAME':
   s.command(cmd);n+=1
 def state():return peek(s,[0xaa,0xab,0xac,0xa9,0x80,0x81])
 over=state();assert over[:3]==[14,1,0],over
 s.command('SCREENSHOT '+str(out/'gameover.png'))
 for name in ['UP','DOWN','LEFT','RIGHT','FIRE']:s.command('STICK LEFT NO'+name)
 s.command('STEP FRAME');s.command('STICK LEFT FIRE')
 for _ in range(3):s.command('STEP FRAME')
 s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
 after=state();assert after[:4]==[0,0,3,0],after
 s.command('SCREENSHOT '+str(out/'restart.png'))
 s.command('STICK LEFT RIGHT');s.command('STEP FRAME');moved=state()
 assert moved[4]==after[4]+1 and moved[5]==after[5],(after,moved)
 assert int(TV.fullmatch(s.command('TV FRAME').decode())[3])==262
 record('restart_summary',frames=n,gameover=over,restarted=after,after_right=moved,status='PASS')
