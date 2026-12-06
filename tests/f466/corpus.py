import sys,json,gzip,hashlib
from pathlib import Path
from collections import Counter
from time import monotonic
from capture import BIN,Session,record
from replay import peek
import capture
capture.record=lambda *args,**kwargs:None
rom,src,out=map(Path,sys.argv[1:4]);name,h=sys.argv[4:6]
def read(n):
 p=src/n
 return p.read_bytes() if p.exists() else gzip.decompress(p.with_suffix(p.suffix+'.gz').read_bytes())
raw=read('inputs.jsonl');assert hashlib.sha256(raw).hexdigest()==h
inputs=[json.loads(l) for l in raw.splitlines()];states=[json.loads(l) for l in read('states.jsonl').splitlines()]
assert len(inputs)==len(states)
out.mkdir(parents=True,exist_ok=True)
(out/'inputs.jsonl').write_bytes(raw)
hist=Counter();bad=[];div=None;held=set();active=0
with (out/'states.jsonl').open('w') as log:
 with Session([str(BIN),'HEADLESS',str(rom)],'f462-corpus-'+name,session_limit=900) as s:
  s.receive(monotonic()+30)
  assert 'v0.57.2' in s.command('VERSION REVISION').decode() and s.command('CARTRIDGE MAPPER').decode().strip()=='F6'
  old=peek(s,range(0x80,0xbb))
  for i,item in enumerate(inputs):
   desired=set(item['buttons'])
   if desired!=held:
    for b in ('LEFT','RIGHT','UP','DOWN','FIRE'):s.command('STICK LEFT NO'+b)
    for b in sorted(desired):s.command('STICK LEFT '+b)
   pins=peek(s,[0x280,0x0c]);exp=255-sum({'LEFT':64,'RIGHT':128,'UP':16,'DOWN':32}.get(b,0) for b in desired)
   assert pins[0]==exp and bool(pins[1]&128)==('FIRE' not in desired),(i,desired,pins,exp)
   held=desired;s.command('STEP FRAME')
   lines=int(s.command('TV FRAME').decode().split('total: ')[1]);hist[lines]+=1
   new=peek(s,range(0x80,0xbb))
   if div is None and (old!=states[i]['before'] or new!=states[i]['after']):div=i+1
   active+=old[0x29]<128 and old[0x2c]>0 and old[0x33]==0
   log.write(json.dumps(dict(frame=i+1,before=old,after=new,scanlines=lines,buttons=sorted(desired),pins=pins))+'\n')
   if (i and lines!=262) or (not i and lines not in (35,262)):
    bad.append([i+1,lines]);record('fault',name=name,frame=i+1,lines=lines,before=old,after=new,timer=s.command('RIOT TIMER').decode(),cpu=s.command('CPU').decode())
    break
   old=new
  s.command('SCREENSHOT '+str(out/'final.png'))
d=dict(name=name,sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),input_sha256=h,pin_qualified=sum(hist.values()),frames=sum(hist.values()),intended=len(inputs),active=active,hist=dict(hist),bad=bad,first_state_divergence=div)
(out/'summary.json').write_text(json.dumps(d,indent=2));print(json.dumps(dict(d,event='f462_replay_summary')))
assert not bad and sum(hist.values())==len(inputs)
