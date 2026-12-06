import json,re,time,pathlib,sys
sys.path.insert(0,str(pathlib.Path('let-me-out/rom/fullgame').resolve()))
import capture
from capture import Session
from replay import peek
capture.record=lambda *a,**k:None
root=pathlib.Path('.').resolve(); out=root/'closure-new';out.mkdir(exist_ok=True)
rom=root/'closure-inputs/accepted/newbuild1/let-me-out.bin'
rows=[];low=255;hits=[]
def tv(s):return list(map(int,re.search(r'FR=(\d+) SL=(\d+) CL=(-?\d+)',s.command('TV').decode()).groups()))
def poke(s,d):
 for a,v in d.items():s.command(f'POKE 0x{a:04x} 0x{v:02x}')
def audio(s):
 a=s.command('AUDIO').decode().strip(); z=re.findall(r'([01]{4}) @ ([01]{5}) \^ ([01]{4})',a)
 assert len(z)==2,a
 return [[int(v,2) for v in x] for x in z]
def runframe(s,label):
 global low
 target=tv(s)[0]+1
 while True:
  s.command('CLEAR BREAKS');s.command(f'BREAK FR {target}')
  for sp in (low-1,low-2):s.command(f'BREAK SP 0x{sp:02x}')
  rep=s.command('RUN').decode();cpu=s.command('CPU').decode();sp=int(re.search(r'SP=([0-9a-f]+)',cpu,re.I)[1],16)
  if 'SP->' in rep:
   low=min(low,sp);hits.append(dict(label=label,cpu=cpu,tv=tv(s),stack=peek(s,range(0xf8,0x100))));assert low>=0xf7
  if tv(s)[0]==target:break
  assert 'SP->' in rep,(rep,cpu)
 s.command('CLEAR BREAKS');r=dict(label=label,tv=tv(s),raster=s.command('TV FRAME').decode(),audio=audio(s),ram=peek(s,range(0x80,0x100)))
 rows.append(r);(out/'targeted-progress.json').write_text(json.dumps(dict(rows=rows,sp_min=low,hits=hits)));return r
def stop(s,pc,bank):
 s.command('CLEAR BREAKS');s.command(f'BREAK PC 0x{pc:04x}')
 for _ in range(60):
  s.command('RUN')
  if bytes(peek(s,range(pc,pc+6)))==rom.read_bytes()[bank*4096+(pc&4095):bank*4096+(pc&4095)+6]:break
 else:raise Exception('stop')
 s.command('CLEAR BREAKS')
def setup(s):
 for key in ['UP','DOWN','LEFT','RIGHT','FIRE']:s.command('STICK LEFT NO'+key)
 poke(s,{0xa9:0,0xac:3,0xb3:0,0x84:0,0x88:0,0xaf:0,0xa0:0,0xa1:0,0xa2:0,0xa3:0,0xa4:0,0xdf:0,0xf6:0})
with Session([str(root/'tools/gopher2600'),'HEADLESS',str(rom)],'HEALTH-closure',session_limit=600) as s:
 s.receive(time.monotonic()+30)
 for i in range(24):s.command('STEP FRAME')
 # Menu and fire start, monitored at each instruction-boundary SP threshold.
 for i in range(3):runframe(s,'menu')
 s.command('STICK LEFT FIRE');runframe(s,'start');s.command('STICK LEFT NOFIRE')
 for i in range(2):runframe(s,'start-settle')
 # Exact natural witnesses and directed simultaneous event states reuse accepted fixtures.
 fs=json.load(open(root/'closure-inputs/accepted/pach/run/corpus-health-directed.json'))
 for f in fs:
  stop(s,0xf02c,0 if peek(s,[0x83])[0]<1 else 3) if False else None
  s.command('BREAK PC 0xf02c');s.command('RUN');s.command('CLEAR BREAKS')
  for i in range(0,120,24):s.command(f'POKE 0x{128+i:04x} '+' '.join(f'0x{x:02x}' for x in f['initial'][i:i+24]))
  for key in ['UP','DOWN','LEFT','RIGHT','FIRE']:s.command('STICK LEFT '+('' if key in f['inputs'][0] else 'NO')+key)
  for j in range(2):runframe(s,f['id']+f'-{j}')
 # Diagnostic audio event invocation: borrow the real once-per-frame audio call
 # and alter only A at ArcadeSound, leaving its authentic call stack/bank return.
 for event in range(7):
  setup(s);stop(s,0xfa90,2);s.command(f'CPU SET A 0x{event:02x}')
  first=runframe(s,f'event{event}-launch')
  assert first['audio'][0][0]==12,(event,first)
  assert first['ram'][0xdf-0x80]==event*16+(4 if event==0 else 12),(event,first['ram'][95])
  for j in range(1,14):runframe(s,f'event{event}-tail{j}')
  assert rows[-1]['ram'][95]==0 and rows[-1]['audio'][0][2]==0,(event,rows[-1])
 # Explicit menu/gameover/music mute and hardware reset control.
 setup(s);poke(s,{0xac:0,0xb3:26,0xdf:0x5c})
 for i in range(32):runframe(s,'gameover')
 assert rows[-1]['audio'][1][2]==0
 s.command('PANEL HOLD RESET');runframe(s,'reset-held');s.command('PANEL RELEASE RESET')
 for i in range(4):runframe(s,'reset-release')
 assert rows[-1]['ram'][0xac-0x80]==3 and rows[-1]['ram'][0xb3-0x80]==0 and rows[-1]['ram'][0xdf-0x80]==0
result=dict(rows=rows,sp_min=low,max_observed_bytes=255-low,hits=hits,rom_sha=__import__('hashlib').sha256(rom.read_bytes()).hexdigest())
(out/'targeted.json').write_text(json.dumps(result,indent=2));print(json.dumps(dict(frames=len(rows),sp_min=low,max_observed_bytes=255-low,rasters=sorted(set(re.findall(r'total: (\d+)',r['raster'])[0] for r in rows)))))
