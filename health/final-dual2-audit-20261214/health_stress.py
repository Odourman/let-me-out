"""Controller-only stock Gopher exploration. No RAM writes; observational."""
import sys,re,json,time,random,hashlib
from pathlib import Path
from collections import Counter
import capture
capture.record=lambda *args,**kwargs:None
from capture import Session
from replay import peek
binary=Path(sys.argv[1]).resolve();rom=Path(sys.argv[2]).resolve();out=Path(sys.argv[3]);out.mkdir(exist_ok=False)
policy=sys.argv[4];seed=int(sys.argv[5]);length=int(sys.argv[6]);rng=random.Random(seed)
assert hashlib.sha256(rom.read_bytes()).hexdigest()=='34af246f12042807bc3ebc82d20a3e0a2751a081b12f0d242c1df6b70f5fc64b'
tot=Counter();directions=['UP','DOWN','LEFT','RIGHT']; held=set();prev=None;events=Counter()
with Session([str(binary),'HEADLESS',str(rom)],'health-cold-'+policy,session_limit=1800) as s, (out/'frames.jsonl').open('w') as f:
 s.receive(time.monotonic()+30);version=s.command('VERSION REVISION').decode().strip();mapper=s.command('CARTRIDGE MAPPER').decode().strip();assert '0.57.2' in version and mapper=='F6'
 for frame in range(1,length+1):
  if frame==25:wanted={'FIRE'}
  elif frame<=26:wanted=set()
  elif policy=='passive':wanted=set()
  elif policy=='constant-fire':wanted={'FIRE'}|({directions[(frame//90)%4]} if frame%360<300 else set())
  else:
   if frame%13==0:direction=rng.choice(directions+[None])
   if frame==27:direction=None
   wanted=({direction} if direction else set())|({'FIRE'} if frame%29<4 else set())
  for key in sorted(held-wanted):s.command('STICK LEFT NO'+key)
  for key in sorted(wanted-held):s.command('STICK LEFT '+key)
  held=wanted;pins=peek(s,[0x280,0x0c]);exp=255-sum({'LEFT':64,'RIGHT':128,'UP':16,'DOWN':32}.get(d,0) for d in held)
  assert pins[0]==exp and bool(pins[1]&128)==('FIRE' not in held)
  s.command('STEP FRAME');tv=s.command('TV FRAME').decode();m=re.search(r'total: (\d+)',tv);assert m;lines=int(m.group(1));tot[lines]+=1;assert lines==262 or (frame==1 and lines==35),(frame,lines)
  vals=peek(s,[0x80,0x81,0xa9,0xac,0xba,0xb3,0xaf,0xaa,0xab,0xe3,*range(0xa0,0xa5)])
  f.write(json.dumps({'frame':frame,'scanlines':lines,'pins':pins,'input':sorted(held),'state':vals},separators=(',',':'))+'\n')
  if prev is not None:
   events['deaths']+=int(vals[3]<prev[3]);events['key_pickup']+=int((prev[6]&127)==1 and (vals[6]&127)==2)
   events['room_done_one']+=int(prev[5]!=1 and vals[5]==1);events['kills']+=sum(a==255 and b<128 for a,b in zip(prev[10:14],vals[10:14]));events['gameover']+=int(prev[3]>0 and vals[3]==0)
  prev=vals
summary={'policy':policy,'seed':seed,'frames':length,'raster':dict(tot),'events':dict(events),'version':version,'mapper':mapper,'rom_sha256':hashlib.sha256(rom.read_bytes()).hexdigest(),'limitations':'No forced RAM, no timing/stack/visual/audio oracle; gameover restart may depend on policy; event counters are simple state transitions.'}
(out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
