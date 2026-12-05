import json,sys,gzip,hashlib,re
from pathlib import Path
from time import monotonic
from capture import BIN,Session,record
from replay import peek
from phase import symbols,stop_at
base,cand,src,out=map(Path,sys.argv[1:5]);out.mkdir(parents=True,exist_ok=True)
name,h=sys.argv[5:7]
def read(n):
 p=src/n
 return p.read_bytes() if p.exists() else gzip.decompress(p.with_suffix(p.suffix+'.gz').read_bytes())
raw=read('inputs.jsonl');assert hashlib.sha256(raw).hexdigest()==h
inputs=[json.loads(l) for l in raw.splitlines()];states=[json.loads(l) for l in read('states.jsonl').splitlines()];n=len(inputs);assert n==len(states)
assert hashlib.sha256(cand.read_bytes()).hexdigest()=='a9a48fd62ca828f7463dc76f2fc15039d7c215babd9c9c6c33be3bae9ffb2e9b'
assert hashlib.sha256(base.read_bytes()).hexdigest() in ('df1ff4137367feed9d83ac02d6e424190db39fd19790b7b66f7190407c2454e2','3856427a9eba945fe8fd6b5658c7bb822a0560afdaecd09cf74872dfb9c5bf31')
expected=states[-1]['scanlines']; fields=[0,1,2,3,4,5,6,7,8,*range(0x11,0x24),0x26,0x29,0x2a,0x2b,0x2c,0x2d,0x2e,0x2f,0x30,0x31,0x32,0x33,0x3a]
def run(rom,mode,inject=None):
 held=set();stages=[];div=None;hist={};bad=[]
 sy=symbols(rom.with_name('map-service.sym'));vi=symbols(rom.with_name('room-video.sym'))
 with Session([str(BIN),'HEADLESS',str(rom)],'f462-'+name+'-'+mode,session_limit=900) as s:
  s.receive(monotonic()+30)
  assert 'v0.57.2' in s.command('VERSION REVISION').decode() and s.command('CARTRIDGE MAPPER').decode().strip()=='F6'
  for i,row in enumerate(inputs):
   desired=set(row['buttons'])
   for b in sorted(held-desired):s.command('STICK LEFT NO'+b)
   for b in sorted(desired-held):s.command('STICK LEFT '+b)
   held=desired
   if i==n-1:break
   s.command('STEP FRAME');lines=int(s.command('TV FRAME').decode().split('total: ')[1]);hist[lines]=hist.get(lines,0)+1
   q=peek(s,range(0x80,0xbb))
   if (lines!=states[i]['scanlines'] or q!=states[i]['after']) and div is None:div=i+1
   if mode=='baseline':assert lines==states[i]['scanlines'] and q==states[i]['after'],(i,lines,q,states[i]['after'])
   elif i>0 and lines!=262:bad.append([i+1,lines])
  prev=peek(s,range(0x80,0xbb))
  if mode=='baseline':assert prev==states[-1]['before']
  if inject is not None and (prev[0x29]>=128 or not prev[0x2c] or prev[0x33]!=0):
   for j,val in enumerate(states[-1]['before']):s.command(f'POKE 0x{0x80+j:04x} 0x{val:02x}')
  stamp=stop_at(s,sy['Gameplay']);entry=peek(s,range(0x80,0xf8));cpu=s.command('CPU').decode();timer=s.command('RIOT TIMER').decode()
  if inject is not None:
   for j,val in enumerate(inject):
    if entry[j]!=val:s.command(f'POKE 0x{0x80+j:04x} 0x{val:02x}')
   assert peek(s,range(0x80,0xf8))==inject and s.command('TV').decode().strip()==stamp
  def capture(label,stamp):
   cpu=s.command('CPU').decode().strip();timer=s.command('RIOT TIMER').decode().strip()
   fr,sl,cl=map(int,re.fullmatch(r'FR=(\d+) SL=(\d+) CL=(-?\d+)',stamp).groups());cc=sl*228+cl
   d=dict(label=label,frame=fr,scanline=sl,colorclock=cc,beam=stamp,cpu=cpu,timer=timer,delta_cpu=None if not stages else (cc-stages[-1]['colorclock'])/3)
   if stages:assert fr==stages[0]['frame'] and cc>=stages[-1]['colorclock'],(label,stamp,stages)
   stages.append(d);record('stage',mode=mode,**d)
  capture('Gameplay',stamp)
  for label in ['MoveNPC','Touch','FinishEvents','SkipUpdate']:capture(label,stop_at(s,sy[label]))
  for label in ['Overscan','Frame']:capture(label,stop_at(s,vi[label]))
  s.command('STEP FRAME');lines=int(s.command('TV FRAME').decode().split('total: ')[1]);after=peek(s,range(0x80,0xbb));s.command('SCREENSHOT '+str(out/(mode+'.png')))
  if mode=='baseline':assert lines==expected and after==states[-1]['after'],(lines,expected,after)
  ov=next(x for x in stages if x['label']=='Overscan');slack=(258*228-68-ov['colorclock'])/3
  return dict(mode=mode,rom_sha=hashlib.sha256(rom.read_bytes()).hexdigest(),prefix_divergence=div,prefix_bad=bad,entry=entry,after=after,final_raster=lines,stages=stages,overscan_to_line258_cycles=slack,forced=inject is not None),entry
b,e=run(base,'baseline');m,_=run(cand,'matched',e)
diff=[(hex(0x80+i),b['after'][i],m['after'][i]) for i in fields if b['after'][i]!=m['after'][i]]
entry_delta=(m['stages'][0]['colorclock']-b['stages'][0]['colorclock'])/3
d=dict(witness=name,base_lines=b['final_raster'],candidate_lines=m['final_raster'],baseline_overscan=b['overscan_to_line258_cycles'],candidate_overscan=m['overscan_to_line258_cycles'],entry_delta_cycles=entry_delta,normalized_candidate_overscan=m['overscan_to_line258_cycles']+entry_delta,observable_diff=diff,baseline=b,matched=m)
(out/'summary.json').write_text(json.dumps(d,indent=2));record('matched_summary',**{k:v for k,v in d.items() if k not in ('baseline','matched')})
assert m['final_raster']==262 and not m['prefix_bad'] and not diff and d['normalized_candidate_overscan']>0
