"""Synthetic state->real console reset, repeated held and FIRE controls."""
import json,time,hashlib,sys
from pathlib import Path
import capture
capture.record=lambda *a,**k:None
from capture import Session
from replay import peek
rom=Path(sys.argv[1]).resolve();exe=Path(sys.argv[2]).resolve();out=Path(sys.argv[3]);out.mkdir(exist_ok=False)
assert hashlib.sha256(rom.read_bytes()).hexdigest()=='34af246f12042807bc3ebc82d20a3e0a2751a081b12f0d242c1df6b70f5fc64b'
rows=[]
with Session([str(exe),'HEADLESS',str(rom)],'console-reset',session_limit=720) as s:
 s.receive(time.monotonic()+30);assert s.command('CARTRIDGE MAPPER').decode().strip()=='F6'
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
 def poke(d):
  for k,v in d.items():s.command(f'POKE 0x{k:04x} 0x{v&255:02x}')
 def frame():
  s.command('STEP FRAME');tv=s.command('TV FRAME').decode().strip();assert 'total: 262' in tv,tv
  a=peek(s,[0xa9,0xac,0xb3,0xba,0xaa,0xab,0xe0,0xe1,0xe2,0xe3,0xc8,0xcf,0xd6,0x84,0x83,0x282,0x0c]);return {'mode':a[0],'lives':a[1],'done':a[2],'room':a[3],'score':a[4]+256*a[5],'scorebcd':a[6:9],'gate':a[9],'best':a[10:13],'shot':a[13],'pressed':a[14],'reset_pin':a[15]&1,'fire_released':bool(a[16]&128),'audio':s.command('AUDIO').decode().strip(),'tv':tv}
 for mode,lives,done,name in [(128,3,0,'ready'),(0,3,0,'gameplay'),(0,2,26,'death'),(0,0,0,'gameover')]:
  for b in ('LEFT','RIGHT','UP','DOWN','FIRE'):s.command('STICK LEFT NO'+b)
  d={0xa9:mode,0xac:lives,0xb3:done,0xba:0,0xaa:0xe8,0xab:3,0xe0:0,0xe1:0x10,0xe2:0,0xe3:2,0xc8:0,0xcf:0x15,0xd6:0,0xaf:0,0xb2:0,0x84:0,0x88:0,0x83:0,0xa0:0,0xa1:0,0xa2:0,0xa3:0,0xa4:0,0xf7:0x10,0xc7:0,0x80:12,0x81:82}
  poke(d);s.command('PANEL HOLD RESET');held=[frame() for _ in range(3)];s.command('PANEL RELEASE RESET');released=frame();row={'case':name,'held':held,'released':released};rows.append(row);(out/'records.json').write_text(json.dumps(rows,indent=2))
  assert all(x['reset_pin']==0 and x['score']==0 and x['lives']==3 and x['gate']==0 for x in held),row
  assert released['reset_pin']==1 and released['score']==0 and released['lives']==3 and released['best']==[0,0x15,0],row
print('SYNTHETIC_RESET_PASS',len(rows))
