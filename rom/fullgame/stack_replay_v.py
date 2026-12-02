"""Cold controller replay using RUN with frame and SP breakpoints.
Actual instruction-boundary SP minimum; no claim about unseen input sequences.
"""
import argparse,json,re
from pathlib import Path
from time import monotonic
from capture import BIN,Session,record
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('input_log',type=Path);a=p.parse_args()
commands=[]
for line in a.input_log.open():
 if not line.startswith('{'):continue
 r=json.loads(line)
 if r.get('event')=='tx':
  cmd=bytes.fromhex(r['hex']).decode().rstrip('\x04')
  if cmd.startswith('STICK LEFT ') or cmd=='STEP FRAME':commands.append(cmd)
minimum=0xff;frames=0
with Session([str(BIN),'HEADLESS',str(a.rom.resolve())],'stack-replay',session_limit=600) as s:
 s.receive(monotonic()+30)
 for cmd in commands:
  if cmd!='STEP FRAME':s.command(cmd);continue
  target=frames+1
  while True:
   s.command('CLEAR BREAKS')
   for threshold in (minimum-1,minimum-2):s.command(f'BREAK SP 0x{threshold:02x}')
   s.command(f'BREAK FR {target}')
   reply=s.command('RUN').decode();cpu=s.command('CPU').decode().strip();tv=s.command('TV').decode().strip()
   sp=int(re.search(r'SP=([0-9a-f]+)',cpu,re.I)[1],16);fr=int(re.search(r'FR=(\d+)',tv)[1]);
   if 'SP->' in reply:
    assert sp in (minimum-1,minimum-2),(reply,cpu,tv);minimum=sp;record('stack_new_low',sp=sp,depth=255-sp,tv=tv,cpu=cpu,timer=s.command('RIOT TIMER').decode().strip());assert minimum>=0xf6,(minimum,'persistent F6 would be at risk')
   if fr==target:break
   assert 'SP->' in reply and fr<target,(reply,cpu,tv,target)
  frames=target
 record('stack_replay_end',frames=frames,min_instruction_sp=minimum,max_observed_bytes=255-minimum,next_unhit_thresholds=[minimum-1,minimum-2])
