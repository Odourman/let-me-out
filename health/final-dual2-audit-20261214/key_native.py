"""Synthetic native drop, pickup and physical door sequence at geometry extremes."""
import json,sys,time,hashlib
from pathlib import Path
import capture
capture.record=lambda *a,**k:None
from capture import Session
from replay import peek
rom=Path(sys.argv[1]).resolve();exe=Path(sys.argv[2]).resolve();cases=json.loads(Path(sys.argv[3]).read_text());out=Path(sys.argv[4]);out.mkdir(exist_ok=False)
assert hashlib.sha256(rom.read_bytes()).hexdigest()=='34af246f12042807bc3ebc82d20a3e0a2751a081b12f0d242c1df6b70f5fc64b'
rows=[]
with Session([str(exe),'HEADLESS',str(rom)],'key-boundary-synthetic',session_limit=720) as s:
 s.receive(time.monotonic()+30);assert s.command('CARTRIDGE MAPPER').decode().strip()=='F6'
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
 def poke(d):
  for k,v in d.items():s.command(f'POKE 0x{k:04x} 0x{v&255:02x}')
 def step():
  s.command('STEP FRAME');tv=s.command('TV FRAME').decode().strip();assert 'total: 262' in tv,tv
  return peek(s,[0x80,0x81,0xaf,0xb0,0xb1,0xb2,0xb3,0xaa,0xab,0xe3,0xac,0xa0,0xa4,0xf7,0xc7])
 for f in cases:
  for b in ('LEFT','RIGHT','UP','DOWN','FIRE'):s.command('STICK LEFT NO'+b)
  room=f['room'];kx,ky=f['key'];px,py=f['player'];door=f['door_example'];initial={0xa9:0,0xba:room,0x80:12,0x81:82,0x84:0,0x88:0,0x83:0,0xaf:0,0xb2:0,0xb3:0,0xac:3,0xa0:1,0xa1:0,0xa2:0,0xa3:0,0xa4:0,0xc7:0,0xf7:0,0xaa:0,0xab:0,0xdf:0,0xf6:0,0xe0:0,0xe1:0,0xe2:0,0xe3:0,0xae:0,0xa6:4,0x91:kx,0x96:ky,0xc8:0,0xcf:0,0xd6:0}
  poke(initial);drop=None
  for i in range(5):
   z=step()
   if z[2]==1:drop=z;break
  row={'case':f,'drop':drop};rows.append(row);(out/'records.json').write_text(json.dumps(rows,indent=2));assert drop and drop[3:5]==[kx,ky],row
  poke({0x80:px,0x81:py});picked=step();row['pickup']=picked;assert picked[2]==2,row
  poke({0x80:door[0],0x81:door[1]});d='DOWN' if room&1 else 'UP';s.command('STICK LEFT '+d);seq=[]
  for i in range(24):
   z=step();seq.append(z)
   if z[6]==1:break
  s.command('STICK LEFT NO'+d);row['exit_sequence']=seq;(out/'records.json').write_text(json.dumps(rows,indent=2));assert seq[-1][6]==1 and seq[-1][7]+256*seq[-1][8]==240,row
print('SYNTHETIC_DROP_PICKUP_EXIT_PASS',len(rows))
