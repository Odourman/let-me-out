import sys,json,gzip,hashlib,re
from pathlib import Path
from time import monotonic
from capture import BIN,Session,record
from replay import peek
from phase import symbols,stop_at
rom,src,out=map(Path,sys.argv[1:4]);variant=sys.argv[4];detail=sys.argv[5]=='detail'
out.mkdir(parents=True,exist_ok=True)
d=json.loads((src/'summary.json').read_text())
raw=gzip.decompress((src/'inputs.jsonl.gz').read_bytes());sr=gzip.decompress((src/'states.jsonl.gz').read_bytes())
assert hashlib.sha256(raw).hexdigest()==d['input_sha256'] and hashlib.sha256(sr).hexdigest()==d['state_sha256']
inputs=[json.loads(l) for l in raw.splitlines()];states=[json.loads(l) for l in sr.splitlines()]
assert len(inputs)==len(states)==d['frames'] and states[-1]['scanlines']==264
sha=hashlib.sha256(rom.read_bytes()).hexdigest();candidate=sha==d['rom_sha256']
assert sha in (d['rom_sha256'],'3856427a9eba945fe8fd6b5658c7bb822a0560afdaecd09cf74872dfb9c5bf31','6279503994dad144e66c9ac84c02afa483b74622c8126d65fd5278b670abef2e')
assert not detail or candidate
(out/'original-input.jsonl').write_bytes(raw)
sy=symbols(rom.with_name('map-service.sym'));vi=symbols(rom.with_name('room-video.sym'))
# Addresses in the executed map-service bank, not static estimates.
labels={}
for name,ad in sy.items():
 if int(ad,16)>=0xf000:labels.setdefault(int(ad,16),[]).append(name)
held=set();diff=None;hist={};bad=[];stages=[];trace=[];n=len(inputs);minimum=255
def beam(s):
 t=s.command('TV').decode().strip();fr,sl,cl=map(int,re.fullmatch(r'FR=(\d+) SL=(\d+) CL=(-?\d+)',t).groups());return fr,sl,cl,sl*228+cl
def pc(s):
 c=s.command('CPU').decode().strip()
 m=re.search(r'PC=(?:0x|\$)?([0-9a-f]{4})',c,re.I)
 assert m,c
 return int(m[1],16),c
with Session([str(BIN),'HEADLESS',str(rom)],'pachinko-new-witness',session_limit=900) as s:
 s.receive(monotonic()+30)
 assert 'v0.57.2' in s.command('VERSION REVISION').decode() and s.command('CARTRIDGE MAPPER').decode().strip()=='F6'
 old=peek(s,range(0x80,0xbb))
 for i,r in enumerate(inputs):
  want=set(r['buttons'])
  if i==n-1:
   if variant=='neutral':want=set()
   elif variant=='no-fire':want.discard('FIRE')
   elif variant=='fire-only':want={'FIRE'}
   elif variant=='horizontal':want={'LEFT'}
   elif variant=='vertical':want={'DOWN'}
  for b in sorted(held-want):s.command('STICK LEFT NO'+b)
  for b in sorted(want-held):s.command('STICK LEFT '+b)
  held=want
  if i==n-1 and detail:
   # Observe from bank-2 LogicUpdate, then every instruction through bank return
   # and Overscan. No state injection or modified ROM.
   stamp=stop_at(s,sy['LogicUpdate'])
   basefr,sl,cl,cc=beam(s)
   for k in range(5000):
    fr,sl,cl,cc=beam(s);addr,c=pc(s)
    if fr!=basefr:raise AssertionError(('unexpected frame rollover',fr,basefr,addr))
    spm=re.search(r'SP=(?:0x|\$)?([0-9a-f]{2})',c,re.I)
    if spm:minimum=min(minimum,int(spm[1],16))
    names=labels.get(addr,[])
    if addr==int(vi['Overscan'],16):names=['Overscan']
    if addr==int(vi['Frame'],16):names=['Frame']
    row=dict(i=k,pc=hex(addr),labels=names,fr=fr,sl=sl,cl=cl,cc=cc,cpu=c)
    if names and any(x in names for x in ('LogicUpdate','ArcadeAudioTick','DeathTicks','Gameplay','FireNewShot','F461ShotSound','F44CheckPoint','HitPoint','ShotTarget','StepShot','F44ShotSubstep','F46ExtraStep','HitBox','MoveNPC','Touch','FinishEvents','SkipUpdate','RoomVideoBank','VideoBank','Overscan','Frame')):
     row['timer']=s.command('RIOT TIMER').decode().strip();stages.append(row);record('phase_hit',**row)
    trace.append(row)
    if addr==int(vi['Frame'],16):break
    s.command('STEP INSTRUCTION')
   else:raise AssertionError('trace cap')
   (out/'instructions.jsonl').write_text(''.join(json.dumps(x)+'\n' for x in trace))
  s.command('STEP FRAME')
  lines=int(s.command('TV FRAME').decode().split('total: ')[1]);new=peek(s,range(0x80,0xbb))
  hist[lines]=hist.get(lines,0)+1
  if i and lines!=262:bad.append([i+1,lines])
  if (old!=states[i]['before'] or new!=states[i]['after'] or lines!=states[i]['scanlines']) and diff is None:diff=i+1
  if candidate and (i<n-1 or variant=='exact'):
   assert old==states[i]['before'] and new==states[i]['after'] and lines==states[i]['scanlines'],(i+1,lines)
  old=new
 s.command('SCREENSHOT '+str(out/'final.png'))
 result=dict(rom_sha256=sha,profile=d['profile'],seed=d['seed'],variant=variant,detail=detail,steps=n,prefix_divergence=diff,final_raster=lines,hist=hist,bad=bad,after=new,final_state_match=new==states[-1]['after'],input_sha256=d['input_sha256'],minimum_sp=minimum if detail else None,stages=stages)
 (out/'summary.json').write_text(json.dumps(result,indent=2));record('witness_summary',**result)
