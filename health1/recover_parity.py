import sys,json,hashlib
from pathlib import Path
from time import monotonic
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'rom/fullgame'))
from capture import Session,BIN,record
from replay import peek
from aperture_audit import TV,native_picture
rom=Path(sys.argv[1]).resolve();inputs=Path(sys.argv[2]);out=Path(sys.argv[3]).resolve();out.mkdir(exist_ok=False)
addresses=[*range(0x80,0x89),0x90,*range(0x91,0xa5),0xa6,*range(0xaa,0xb4),0xba,0xdf,*range(0xe0,0xe5)]
commands=[]
for l in inputs.open():
 r=json.loads(l)
 if r.get('event')=='tx':
  cmd=bytes.fromhex(r['hex']).decode().rstrip('\x04')
  if cmd.startswith(('STICK LEFT ','PANEL ')) or cmd=='STEP FRAME':commands.append(cmd)
(out/'identity.json').write_text(json.dumps({'sha256':hashlib.sha256(rom.read_bytes()).hexdigest(),'input_sha256':hashlib.sha256('\n'.join(commands).encode()).hexdigest(),'addresses':addresses}))
i=0
with (out/'frames.jsonl').open('w') as dst,Session([str(BIN),'HEADLESS',str(rom)],'health-recovery-parity',session_limit=300) as s:
 s.receive(monotonic()+30)
 for cmd in commands:
  s.command(cmd)
  if cmd!='STEP FRAME':continue
  i+=1
  if i<24:continue
  state=peek(s,addresses);b=TV.fullmatch(s.command('TV FRAME').decode());assert b
  png=out/f'{i:04d}.png';s.command(f'SCREENSHOT {png}')
  rgb=native_picture(png,(int(b[1]),int(b[2])))
  dst.write(json.dumps({'frame':i,'scanlines':int(b[3]),'state':state,'rgb_sha256':hashlib.sha256(bytes(v for p in rgb for v in p)).hexdigest()})+'\n')
 record('parity_complete',frames=i)
