"""Observe real MenuDR1 indexed stores and SP in stock Gopher; no RAM writes."""
import json,re,sys,time,hashlib
from pathlib import Path
import capture
capture.record=lambda *a,**k:None
from capture import Session
rom=Path(sys.argv[1]).resolve();exe=Path(sys.argv[2]).resolve();out=Path(sys.argv[3]);out.mkdir(exist_ok=False)
assert hashlib.sha256(rom.read_bytes()).hexdigest()=='34af246f12042807bc3ebc82d20a3e0a2751a081b12f0d242c1df6b70f5fc64b'
pcs=(0xf82d,0xf85f,0xf891,0xf8c3,0xf8f5);rows=[]
with Session([str(exe),'HEADLESS',str(rom)],'menu-stack-alias',session_limit=300) as s:
 s.receive(time.monotonic()+30);assert s.command('CARTRIDGE MAPPER').decode().strip()=='F6'
 for pc in pcs:s.command(f'BREAK PC 0x{pc:04x} & BANK 1')
 for _ in range(10):
  reply=s.command('RUN').decode();cpu=s.command('CPU').decode().strip();tv=s.command('TV').decode().strip()
  m=re.search(r'PC=([0-9a-f]+) A=([0-9a-f]+) X=([0-9a-f]+) Y=([0-9a-f]+) SP=([0-9a-f]+)',cpu,re.I);assert m,(reply,cpu)
  pc,a,x,y,sp=[int(t,16) for t in m.groups()];target=0xef+y
  row={'pc':hex(pc),'y':y,'effective':hex(target),'sp':hex(sp),'cpu':cpu,'tv':tv,'break':reply};rows.append(row);(out/'rows.json').write_text(json.dumps(rows,indent=2))
  assert pc in pcs and y<=9 and target<=0xf8 and target<sp+1,row
 assert {r['y'] for r in rows}==set(range(10)),rows
print('NATIVE_MENU_STACK_ALIAS_PASS',len(rows),'max_target',max(int(r['effective'],16) for r in rows),'min_sp',min(int(r['sp'],16) for r in rows))
