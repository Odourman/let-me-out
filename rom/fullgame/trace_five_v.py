"""Actual Gopher physical packet timing and stack breakpoints; not full-system proof."""
import argparse,re
from pathlib import Path
from time import monotonic
from collections import Counter
from capture import BIN,Session,record
from phase import symbols,stop_at
from prove_progression import carry_fixture
from door_trial import controller
from replay import peek
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('symdir',type=Path);p.add_argument('edge',choices=('top','bottom'));a=p.parse_args()
video=symbols(a.symdir/'room-video.sym');logic=symbols(a.symdir/'logic.sym');service=symbols(a.symdir/'map-service.sym')
with Session([str(BIN),'HEADLESS',str(a.rom.resolve())],'five-physical',session_limit=180) as s:
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 carry_fixture(s,a.edge,Counter());controller(s,None);s.command('STEP FRAME');assert peek(s,[0xba])==[1]
 for base,vals in [(0x91,(109,92,29,77,45)),(0x96,(86,)*5),(0x9b,(4,4,0,12,0)),(0xa0,(255,)*5)]:
  for addr,val in enumerate(vals,base):s.command(f'POKE 0x{addr:04x} 0x{val:02x}')
 for addr,val in ((0x80,12),(0x81,34),(0x84,0),(0x88,0),(0xaf,0),(0x90,1),(0xa6,1),(0xb2,0),(0xb3,0)):
  s.command(f'POKE 0x{addr:04x} 0x{val:02x}')
 s.command('STEP FRAME')
 stages=[(video,'PlanFrame'),(video,'Schedule'),(logic,'UnifiedSchedule'),(video,'EndPlan'),(service,'UnifiedPlanner'),(service,'UnifiedAccept'),(service,'UnifiedReturn'),(video,'AssistPlanDone'),(logic,'FivePlanBody'),(logic,'FiveInstall'),(logic,'FiveReturn'),(video,'PositionFrame'),(video,'BlankWait'),(video,'AssistInstallRegisters'),(video,'HPairSetup'),(video,'FiveFirst'),(video,'FiveBody'),(video,'FiveExit')]
 for table,name in stages:
  tv=stop_at(s,table[name]);record('sample',label=name,tv=tv,cpu=s.command('CPU').decode().strip(),timer=s.command('RIOT TIMER').decode().strip(),ram=peek(s,[0xdc,0xde,0xec,0xf2,0xf4,0xea,0xeb,0xce,0xcf,0xf6,0xf7]))
 # Breakpoint on the recurring line and trace each actual instruction,
 # including page-crossing costs, through next WSYNC.
 stop_at(s,video['FiveBody'])
 for i in range(28):
  cpu=s.command('CPU').decode().strip();tv=s.command('TV').decode().strip();record('instruction',i=i,cpu=cpu,tv=tv)
  s.command('STEP INSTRUCTION')
