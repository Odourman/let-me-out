import sys,json
from pathlib import Path
from time import monotonic
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'build-source/rom/fullgame'))
from capture import Session,BIN,record
from replay import peek
from door_trial import controller
r=Path(__file__).parent
with Session([str(BIN),'HEADLESS',str((r/'official.bin').resolve())],'HEALTH-event-priority',session_limit=90) as s:
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME');controller(s,None)
 def fixture(name,patch):
  d={0x80:12,0x81:82,0xa9:0,0xac:1,0xba:0,0xb3:0,0x88:1,0x84:0,0xaa:0,0xab:0,0xe0:0,0xe1:0,0xe2:0,0xe3:0,0xaf:0,0xae:0,0xb2:0,0xa6:1,**{0xa0+i:0 for i in range(5)},**{0x91+i:100 for i in range(5)},**{0x96+i:120 for i in range(5)}};d.update(patch)
  for addr,v in d.items():s.command(f'POKE 0x{addr:04x} 0x{v:02x}')
  s.command('CPU');controller(s,'RIGHT' if 'contact' in name or 'extra-life' in name else None);before=peek(s,[0xaa,0xab,0xac,0xaf,0xb3,0xa0,0xb0,0xb1]);s.command('STEP FRAME');after=peek(s,[0xaa,0xab,0xac,0xaf,0xb3,0xa0,0xb0,0xb1]);record('priority_case',name=name,before=before,after=after,field_order=['Points','PointsHi','Lives','KeyState','RoomDone','Life0','KeyX','KeyY'],fixture={hex(k):v for k,v in d.items()},tv=s.command('TV FRAME').decode());s.command(f'SCREENSHOT {(r/(name+".png")).resolve()}')
  s.command('STEP FRAME');record('priority_next',name=name,state=peek(s,[0xaa,0xab,0xac,0xaf,0xb3,0x80,0x81,0x88,*range(0x91,0x9b)]));s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
 fixture('K1-new-key-under-player',{0xa0:1,0x91:12,0x96:82})
 fixture('K1-lethal-contact-existing-key',{0xa0:255,0x91:20,0x96:82,0xaf:1,0xb0:20,0xb1:82})
 fixture('K1-unearned-extra-life',{0xa0:255,0x91:20,0x96:82,0xaf:1,0xb0:20,0xb1:82,0xaa:194,0xab:1,0xe0:0x50,0xe1:4})
