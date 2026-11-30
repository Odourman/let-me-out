"""Physical strobe trace for the fixed-X RESP1 experiment (directed POKE)."""
import argparse
from pathlib import Path
from time import monotonic
from collections import Counter
from capture import BIN,Session,record
from phase import symbols,stop_at
from prove_progression import carry_fixture
from door_trial import controller
from replay import peek
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('sym',type=Path);p.add_argument('edge',choices=('top','bottom'));a=p.parse_args();syms=symbols(a.sym)
with Session([str(BIN),'HEADLESS',str(a.rom.resolve())],'resp1-trace') as s:
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 carry_fixture(s,a.edge,Counter());controller(s,None);s.command('STEP FRAME');assert peek(s,[0xba])==[1]
 for base,vals in [(0x91,(133,20,44,100,70)),(0x96,(86,)*5),(0x9b,(4,8,12,0,0)),(0xa0,(255,)*5)]:
  for addr,val in enumerate(vals,base):s.command(f'POKE 0x{addr:04x} 0x{val:02x}')
 for addr,val in ((0x80,12),(0x81,34),(0x84,0),(0x88,0),(0xaf,0),(0x90,1),(0xa6,1),(0xb2,0),(0xb3,0)):
  s.command(f'POKE 0x{addr:04x} 0x{val:02x}')
 s.command('STEP FRAME');stop_at(s,syms['HPairBody'])
 for i in range(75):
  record('resp_instruction',cpu=s.command('CPU').decode().strip(),tv=s.command('TV').decode().strip(),tia=s.command('TIA').decode().strip())
  s.command('STEP INSTRUCTION')
