"""Synthetic prepared predecessor, stock Gopher execution of Dual2 transactions."""
import json,sys,time,hashlib
from pathlib import Path
import capture
capture.record=lambda *a,**k:None
from capture import Session
from replay import peek
rom=Path(sys.argv[1]).resolve();exe=Path(sys.argv[2]).resolve();out=Path(sys.argv[3]);out.mkdir(exist_ok=False)
assert hashlib.sha256(rom.read_bytes()).hexdigest()=='34af246f12042807bc3ebc82d20a3e0a2751a081b12f0d242c1df6b70f5fc64b'
def bcd(n):return (n//10)*16+n%10
def dec(v):return (v[0]>>4)*10+(v[0]&15)+100*((v[1]>>4)*10+(v[1]&15))+10000*((v[2]>>4)*10+(v[2]&15))
cases=[]
with Session([str(exe),'HEADLESS',str(rom)],'event-order',session_limit=720) as s:
 s.receive(time.monotonic()+30);assert s.command('CARTRIDGE MAPPER').decode().strip()=='F6'
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
 def poke(d):
  for k,v in d.items():s.command(f'POKE 0x{k:04x} 0x{v&255:02x}')
 def snapshot():
  a=peek(s,[0x80,0x81,0xaf,0xb2,0xb3,0xaa,0xab,0xe3,0xac,0xa0,0xa1,0xa4,0xf7,0xc7,0xc8,0xcf,0xd6]);return {'xy':a[:2],'key':a[2],'unlock':a[3],'done':a[4],'committed':a[5]+256*a[6],'gate':a[7],'lives':a[8],'life':a[9:11],'preview':dec(a[11:14]),'best':dec(a[14:17])}
 def setup(score,gate,case):
  lo,mid,hi=bcd(score%100),bcd(score//100%100),bcd(score//10000)
  d={0xa9:0,0xba:0,0x80:12,0x81:82,0x84:0,0x88:0,0x83:0,0xaf:0,0xb2:0,0xb3:0,0xac:3,0xa0:0,0xa1:0,0xa2:0,0xa3:0,0xa4:lo,0xc7:hi,0xf7:mid,0xaa:score&255,0xab:score>>8,0xdf:0,0xf6:0,0xe0:lo,0xe1:mid,0xe2:hi,0xe3:gate,0xae:3,0xa6:4,0xc8:lo,0xcf:mid,0xd6:hi}
  if case=='kill_and_pickup':d.update({0xaf:1,0xb0:12,0xb1:82,0x91:25,0x96:26,0xa0:255,0x84:1,0x85:24,0x86:26,0x87:8,0x88:0})
  if case=='death_and_pickup':d.update({0xaf:1,0xb0:12,0xb1:82,0x91:12,0x96:82,0xa0:255,0x88:1})
  if case=='death_and_exit':d.update({0x80:74,0x81:1,0xaf:2,0xb2:1,0x91:74,0x96:8,0xa0:255,0x88:1})
  if case=='exit':d.update({0x80:74,0x81:1,0xaf:2,0xb2:1})
  poke(d)
 def run(case,score,gate,up=False):
  for b in ('LEFT','RIGHT','UP','DOWN','FIRE'):s.command('STICK LEFT NO'+b)
  setup(score,gate,case)
  if up:s.command('STICK LEFT UP')
  before=snapshot();s.command('STEP FRAME');tv=s.command('TV FRAME').decode().strip();after=snapshot()
  row={'case':case,'initial_score':score,'old_gate':gate,'before':before,'after':after,'tv':tv};cases.append(row);(out/'records.json').write_text(json.dumps(cases,indent=2));assert 'total: 262' in tv,row
  if up:s.command('STICK LEFT NOUP')
  return after,row
 a,r=run('kill_and_pickup',500,1);assert a['life'][0]==24 and a['key']==2 and a['preview']==560 and a['committed']==500,r
 a,r=run('death_and_pickup',500,1);assert a['lives']==2 and a['done']>=3 and a['key']==1 and a['committed']==500 and a['preview']==500,r
 a,r=run('death_and_exit',500,1,True);assert a['lives']==2 and a['done']>=3 and a['committed']==500 and a['preview']==500,r
 for score,gate,life,g in [(0,0,3,0),(379,0,3,0),(380,0,4,1),(500,1,3,1),(880,1,4,2),(65500,131,3,131),(380,1,3,1)]:
  a,r=run('exit',score,gate,True);target=min(65535,score+120);assert a['done']==1 and a['committed']==target and a['best']==target and a['lives']==life and a['gate']==g,r
print('SYNTHETIC_EVENT_ORDER_PASS',len(cases))
