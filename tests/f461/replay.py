import sys,json,hashlib
from pathlib import Path
from collections import Counter
from time import monotonic
from capture import BIN,Session,record
from replay import peek
from aperture_audit import TV
rom,src,out=map(Path,sys.argv[1:4]);seed=int(sys.argv[4])
refs={(4604,'blind'),(777,'blind'),(777,'panic'),(777,'aggressive')}
sha=hashlib.sha256(rom.read_bytes()).hexdigest()
badall=[];results=[]
for folder in sorted(src.iterdir()):
 if not folder.is_dir() or not (folder/'inputs.jsonl').exists():continue
 raw=(folder/'inputs.jsonl').read_bytes();orig=[json.loads(l) for l in raw.splitlines()];states=[json.loads(l) for l in (folder/'states.jsonl').read_text().splitlines()]
 assert len(orig)==len(states)
 oldsummary=json.loads((folder/'summary.json').read_text())
 if not oldsummary['bad']:continue
 variants=['exact','neutral-last'] if (seed,folder.name) in refs else ['exact']
 for variant in variants:
  inputs=[dict(x) for x in orig]
  if variant=='neutral-last':inputs[-1]['buttons']=[]
  label=folder.name+'-'+variant
  hist=Counter();bad=[];div=None;state_div=None;shot_steps=Counter();held=set();active=0
  with (out/(label+'.jsonl')).open('w') as log:
   with Session([str(BIN),'HEADLESS',str(rom)],'f461-replay',session_limit=720) as s:
    s.receive(monotonic()+30)
    assert 'v0.57.2' in s.command('VERSION REVISION').decode() and s.command('CARTRIDGE MAPPER').decode().strip()=='F6'
    old=peek(s,range(0x80,0xbb))
    for i,item in enumerate(inputs):
     desired=set(item['buttons'])
     for b in sorted(held-desired):s.command('STICK LEFT NO'+b)
     for b in sorted(desired-held):s.command('STICK LEFT '+b)
     held=desired;s.command('STEP FRAME')
     top,bot,t=map(int,TV.fullmatch(s.command('TV FRAME').decode()).groups());hist[t]+=1
     new=peek(s,range(0x80,0xbb))
     if div is None and (old!=states[i]['before'] or new!=states[i]['after'] or t!=states[i]['scanlines']):div=i+1
     if state_div is None and (old!=states[i]['before'] or new!=states[i]['after']):state_div=i+1
     if old[4] and new[4]:shot_steps[max(abs(old[5]-new[5]),abs(old[6]-new[6]))]+=1
     active+=old[0x29]<128 and old[0x2c]>0 and old[0x33]==0
     if (i>0 and t!=262) or (i==0 and t not in (35,262)):
      bad.append([i+1,t]);s.command('SCREENSHOT '+str(out/(label+'-bad.png')))
      record('fault',seed=seed,policy=folder.name,variant=variant,frame=i+1,lines=t,cpu=s.command('CPU').decode(),timer=s.command('RIOT TIMER').decode(),before=old,after=new)
     log.write(json.dumps(dict(frame=i+1,before=old,after=new,scanlines=t,buttons=sorted(desired)))+'\n')
     old=new
  d=dict(seed=seed,policy=folder.name,variant=variant,input_sha256=hashlib.sha256(raw).hexdigest(),frames=len(inputs),active=active,hist=dict(hist),bad=bad,first_divergence=div,first_state_divergence=state_div,shot_steps=dict(shot_steps),rom_sha256=sha,original_final=states[-1]['scanlines'],final_state_equal=old==states[-1]['after'])
  record('replay_summary',**d);results.append(d);badall.extend(bad)
(out/'summary.json').write_text(json.dumps(results,indent=2))
record('aggregate',seed=seed,count=len(results),bad=badall)
assert not badall
