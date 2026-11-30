"""Cold all-room controller-only adaptive route for experimental arcade RNG.
RAM is read only, never seeded. Record actual failure rather than assume success.
"""
import argparse,hashlib
from collections import Counter
from pathlib import Path
from time import monotonic
from capture import BIN,Session,record
from prove_progression import play_room,frame,audit,read_state
from door_trial import controller
from map_bank import load_maps,MAPS
from build import ROOT,HERE
from replay import peek
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('out',type=Path);p.add_argument('edge',choices=('top','bottom'));p.add_argument('--wait',type=int,default=24);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);out=a.out.resolve()
record('identity',sha256=hashlib.sha256(a.rom.read_bytes()).hexdigest(),wait=a.wait)
with Session([str(BIN),'HEADLESS',str(a.rom.resolve())],'arcade-natural',session_limit=720) as s:
 s.receive(monotonic()+30)
 for _ in range(a.wait):s.command('STEP FRAME')
 for i,rows in enumerate(load_maps(ROOT,HERE).values()):
  counts=Counter();controller(s,None);audit(s,out,i,rows,counts,f'room-{i+1}',a.edge)
  assert peek(s,[0xba])==[i]
  record('entry',room=MAPS[i],forms=[(n>>2)&3 for n in peek(s,range(0x9b,0xa0))],carrier=peek(s,[0xae])[0])
  ok=play_room(s,rows,a.edge,counts);controller(s,None)
  lo,hi,lives=peek(s,[0xaa,0xab,0xac]);bcd=peek(s,range(0xe0,0xe4));score=lo+hi*256;decimal=int(''.join(f'{v:02x}' for v in bcd[:3][::-1]));assert decimal==score,(bcd,score)
  record('room_exit',room=MAPS[i],success=ok,score=score,lives=lives,bcd=bcd,scanlines=dict(counts),state=read_state(s));assert ok
  frame(s,counts);assert peek(s,[0xba])==[min(i+1,3)]
