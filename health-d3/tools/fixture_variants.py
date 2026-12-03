"""Fresh-process replay of failed fixture; no preceding fixture required."""
import sys,json,re,hashlib,os
from pathlib import Path
from time import monotonic
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'rom/fullgame'))
from capture import Session,BIN,record
from replay import peek
from door_trial import controller
rom=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]).resolve();out.mkdir(parents=True,exist_ok=True)
sy={p[0]:int(p[1],16) for l in (rom.parent/'video.sym').read_text().splitlines() if len(p:=l.split())>=2 and re.fullmatch('[0-9a-f]{4}',p[1])};data=rom.read_bytes()
records=[json.loads(l) for l in Path('health-d3/evidence/prior-budget-fixtures.jsonl').open() if '"event": "budget_fixture"' in l];failed=next(r for r in records if r['expired']);v=failed['initial']
keep=[0x80,0x81,0x82,0x83,0x84,0x85,0x86,0x87,0x88,0x90,*range(0x91,0xa5),0xa6,0xa9,0xac,0xae,0xaf,0xb0,0xb1,0xb2,0xb3,0xba]
record('identity',sha256=hashlib.sha256(data).hexdigest(),fixture={hex(a):v[a-0x80] for a in keep},note='injected state, natural reachability unproven')
with Session([str(BIN),'HEADLESS',str(rom)],'isolated-budget-fixture',session_limit=120) as s:
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');controller(s,None)
 s.command(f'BREAK PC 0x{sy["Frame"]:04x}');s.command('RUN');s.command('CLEAR BREAKS')
 for ad,val in json.loads(os.environ.get('FIXTURE_PATCH','{}')).items():v[int(ad,0)-0x80]=val
 for a in keep:s.command(f'POKE 0x{a:04x} 0x{v[a-0x80]:02x}')
 for j in range(1):
  pending={sy[k]:k for k in ('WaitBlank','Overscan','Frame')}
  for p in pending:s.command(f'BREAK PC 0x{p:04x}')
  for _ in range(40):
   s.command('RUN');tv=s.command('TV').decode();cpu=s.command('CPU').decode();pc=int(re.search(r'PC=([0-9a-f]+)',cpu,re.I)[1],16)
   if pc not in pending:continue
   off=pc&4095;actual=bytes(peek(s,range(pc,pc+6)))
   if actual not in (data[off:off+6],data[12288+off:12288+off+6]):continue
   label=pending.pop(pc)
   record('isolated_point',frame=j+1,phase=label,tv=tv,cpu=cpu,timer=s.command('RIOT TIMER').decode(),ram=peek(s,range(0x80,0x100)))
   if label=='Frame':break
   s.command('CLEAR BREAKS')
   for p in pending:s.command(f'BREAK PC 0x{p:04x}')
  else:raise RuntimeError('limit')
  s.command('CLEAR BREAKS');record('isolated_frame',frame=j+1,total=s.command('TV FRAME').decode());s.command(f'SCREENSHOT {out/(str(j+1)+".png")}')
