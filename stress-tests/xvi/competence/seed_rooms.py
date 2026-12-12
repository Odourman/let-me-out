import sys,time,json
from pathlib import Path
P=Path(__file__).parent;sys.path.insert(0,str(P/'src/rom/fullgame'));import capture;capture.record=lambda *a,**k:None
from capture import Session
from replay import peek
r=P/'runtime';results=[]
for seed in [13,21,29,45,53,69,77,85,101,109]:
 with Session([str(r/'observer'),'HEADLESS',str(r/'HUD.bin')],'cold-room-seed',session_limit=30) as s:
  s.receive(time.monotonic()+15)
  for i in range(seed):s.command('STEP FRAME')
  s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME');z=peek(s,[0xba,0xa9]);results.append([seed,*z]);print(seed,z,flush=True)
(P/'cold-seed-rooms.json').write_text(json.dumps(results,indent=2))
