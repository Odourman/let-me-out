import json,sys,time
from pathlib import Path
import capture
from capture import Session,BIN
from replay import peek
capture.record=lambda *a,**k:None
rom,rows,out=Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3])
dirs=[(),('UP',),('DOWN',),('LEFT',),('RIGHT',),('LEFT','UP'),('RIGHT','UP'),('LEFT','DOWN'),('RIGHT','DOWN')]
public=[*range(9),16,*range(17,21),*range(22,26),*range(27,31),*range(32,36),*range(41,52),58,118]
bad=[];n=0
with Session([str(BIN),'HEADLESS',str(rom)],'p16-direct-parity',session_limit=1800) as s,out.open('w') as f:
 s.receive(time.monotonic()+30);assert 'v0.57.2' in s.command('VERSION REVISION').decode();assert s.command('CARTRIDGE MAPPER').decode().strip()=='F6'
 old=None
 for l in rows.open():
  r=json.loads(l);d,fire,reset=r['input'];buttons=set(dirs[d])|({'FIRE'} if fire else set())
  if old!=(buttons,reset):
   for b in ('LEFT','RIGHT','UP','DOWN','FIRE'):s.command('STICK LEFT NO'+b)
   for b in sorted(buttons):s.command('STICK LEFT '+b)
   s.command('PANEL HOLD RESET' if reset else 'PANEL RELEASE RESET');old=(buttons,reset)
  pins=peek(s,[0x280,0x0c,0x282]);assert pins[0]&240==r['pins'][0]&240 and pins[1]&128==r['pins'][1]&128 and pins[2]&1==r['pins'][2]&1,(pins,r)
  s.command('STEP FRAME');raster=int(s.command('TV FRAME').decode().split('total: ')[1]);q=peek(s,range(128,248));diff={hex(i+128):[q[i],r['post'][i]] for i in public if q[i]!=r['post'][i]}
  n+=1;f.write(json.dumps(dict(index=n,raster=raster,direct_raster=r['raster'],public_diff=diff,pins=pins,direct_pins=r['pins'],post=q))+'\n')
  if raster!=r['raster'] or diff:bad.append(dict(index=n,diff=diff,raster=[raster,r['raster']]))
 print(json.dumps(dict(event='parity_summary',frames=n,divergence_count=len(bad),first=bad[:3])))
 assert not bad,bad[:3]
