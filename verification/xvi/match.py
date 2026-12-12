import sys,os,re,json,time
from pathlib import Path
import capture
capture.record=lambda *a,**k:None
exe,rom,out=sys.argv[1:4]; out=Path(out).resolve();out.mkdir(exist_ok=True)
with capture.Session([str(Path(exe).resolve()),'HEADLESS',str(Path(rom).resolve())],'independent',session_limit=2400) as s, (out/'frames.jsonl').open('w') as log:
 s.receive(time.monotonic()+70)
 print(s.command('VERSION REVISION'),s.command('CARTRIDGE MAPPER'),flush=True)
 d=None;f=False
 for n,(x,y) in enumerate(json.load(open('pads.json')),1):
  if x!=d:
   if d:s.command('STICK LEFT NO'+d)
   if x:s.command('STICK LEFT '+x)
   d=x
  if y!=f:f=y;s.command('STICK LEFT '+('FIRE' if f else 'NOFIRE'))
  s.command('STEP FRAME')
  ram=[int(z,16) for l in s.command('RAM').decode().splitlines() if re.match(r'^000000[0-7]0 ',l) for z in l.split('|')[0].split()[1:]]
  scan=int(s.command('TV FRAME').decode().split('total: ')[-1])
  assert len(ram)==128 and (scan==262 or n==1)
  audio=s.command('AUDIO').decode().strip()
  log.write(json.dumps([n,scan,ram,audio])+'\n')
  if n in [2,24,96,125,345,491,498,509,515,550,830,842,880,897,899,903,2186,2188,2668,2674,2920,3015,3025,3600,4000,4204]:s.command('SCREENSHOT '+str(out/f'{n}.png'))
  if n%500==0:print(n,flush=True)
