"""Synthetic prepared RAM -> actual Gopher Dual2 game events; not natural play."""
from pathlib import Path
import json,time,hashlib,sys
import capture
capture.record=lambda *a,**k:None
from capture import Session
from replay import peek
from map_bank import load_maps
from build import ROOT,HERE
from prove_progression import walkable
rom=Path(sys.argv[1]).resolve();exe=Path(sys.argv[2]).resolve();out=Path(sys.argv[3]);out.mkdir(exist_ok=False)
assert hashlib.sha256(rom.read_bytes()).hexdigest()=='34af246f12042807bc3ebc82d20a3e0a2751a081b12f0d242c1df6b70f5fc64b'
maps=list(load_maps(ROOT,HERE).values()); rows=[]
def bcd(n):return (n//10)*16+n%10
def decimal(v):return (v[0]>>4)*10+(v[0]&15)+100*((v[1]>>4)*10+(v[1]&15))+10000*((v[2]>>4)*10+(v[2]&15))
def amounts(n):return (bcd(n%100),bcd(n//100%100),bcd(n//10000))
with Session([str(exe),'HEADLESS',str(rom)],'health-score-fixtures',session_limit=720) as s:
 s.receive(time.monotonic()+30);assert s.command('CARTRIDGE MAPPER').decode().strip()=='F6'
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
 def poke(d):
  for k,v in d.items():s.command(f'POKE 0x{k:04x} 0x{v&255:02x}')
 def one(n,kind,room):
  for button in ('LEFT','RIGHT','UP','DOWN','FIRE'):s.command('STICK LEFT NO'+button)
  low,mid,high=amounts(n)
  state={0xa9:0,0xba:room,0x80:12,0x81:82,0x84:0,0x88:0,0x83:0,0xaf:0,0xb2:0,0xb3:0,0xac:3,0xa0:0,0xa1:0,0xa2:0,0xa3:0,0xc7:high,0xa4:low,0xf7:mid,0xaa:n&255,0xab:n>>8,0xdf:0,0xf6:0,0xe0:low,0xe1:mid,0xe2:high,0xe3:n//500,0xae:3,0xa6:4}
  if kind=='kill':
   x,y=next((x,y) for y in range(26,146) for x in range(22,140) if walkable(maps[room],(x,y)) and maps[room][y//8][(x-1)//4]=='.' and walkable(maps[room],(x+1,y)))
   state.update({0x91:x,0x96:y,0xa0:255,0x84:1,0x85:x-1,0x86:y,0x87:8,0xa6:4,0x88:0})
  else:state.update({0xaf:1,0xb0:12,0xb1:82})
  poke(state);before=peek(s,[0xa4,0xf7,0xc7,0xaf,0xa0]);s.command('STEP FRAME');after=peek(s,[0xa4,0xf7,0xc7,0xaf,0xa0]);tv=s.command('TV FRAME').decode();got=decimal(after[:3]);expected=max(0,n-60) if kind=='kill' else min(65535,n+120)
  event=after[4]==24 if kind=='kill' else after[3]==2
  row={'room':room,'initial':n,'event':kind,'before':before,'after':after,'expected':expected,'got':got,'event_observed':event,'tv':tv.strip()};rows.append(row);(out/'records.json').write_text(json.dumps(rows,indent=2))
  assert event and got==expected and 'total: 262' in tv,row
 for room in range(4):
  for n in (0,1,59,60,61,379,499,500,501,999,1000,65415,65416,65475,65534,65535):
   for kind in ('kill','pickup'):one(n,kind,room)
print('NATIVE_SYNTHETIC_PASS',len(rows))
