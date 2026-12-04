import json,sys,hashlib,re
from pathlib import Path
from time import monotonic
from capture import BIN,Session,record
from replay import peek
from phase import symbols,stop_at
base,cand=map(Path,sys.argv[1:3]);w=sys.argv[3];out=Path(sys.argv[4])
refs={'blind4604':('4604','blind',716,264,'20c9218c9db8ebb7904cbed4a3e0ae97b7af815340ef25e4e767235743085d40'),'blind777':('777','blind',912,263,'13530a21e438b46c2ba6f604c53a8f3048f26ec130b71aa3731a980c295924d6'),'panic777':('777','panic',922,263,'796ac6b901812e4a7c60fcc9612037bf06144b918d96dc2fac9963b2c88c2004'),'aggressive777':('777','aggressive',1305,263,'30c999094b5a8509b4a79501d6a7fbbae700aa023d120f1482c95799ab03636a')}
seed,policy,n,expected,h=refs[w];src=Path('/tmp/pilot'+seed)/policy
raw=(src/'inputs.jsonl').read_bytes();assert hashlib.sha256(raw).hexdigest()==h
inputs=[json.loads(l) for l in raw.splitlines()];states=[json.loads(l) for l in (src/'states.jsonl').read_text().splitlines()]
assert len(inputs)==len(states)==n
(out/'original-input.jsonl').write_bytes(raw)
results={}
def run(rom,mode,inject=None):
 held=set();stages=[];div=None
 with Session([str(BIN),'HEADLESS',str(rom)],'f461-phases-'+mode,session_limit=720) as s:
  s.receive(monotonic()+30)
  assert 'v0.57.2' in s.command('VERSION REVISION').decode() and s.command('CARTRIDGE MAPPER').decode().strip()=='F6'
  for i,row in enumerate(inputs):
   desired=set(row['buttons'])
   for b in sorted(held-desired):s.command('STICK LEFT NO'+b)
   for b in sorted(desired-held):s.command('STICK LEFT '+b)
   held=desired
   if i==n-1:break
   s.command('STEP FRAME')
   lines=int(s.command('TV FRAME').decode().split('total: ')[1]);q=peek(s,range(0x80,0xbb))
   if (lines!=states[i]['scanlines'] or q!=states[i]['after']) and div is None:div=i+1
   if mode=='baseline':assert lines==states[i]['scanlines'] and q==states[i]['after'],i
   else:assert lines==262 or i==0,(mode,i,lines)
  prev=peek(s,range(0x80,0xbb))
  # Natural path can differ because timer-gated extra steps are observable.
  # The explicitly injected mode compares the same logic entry RAM, excluding
  # the return-address stack. All other tests remain controller-only.
  if mode=='baseline':assert prev==states[-1]['before']
  if mode=='natural' and (prev[0x29]>=128 or not prev[0x2c] or prev[0x33]!=0):
   s.command('STEP FRAME')
   lines=int(s.command('TV FRAME').decode().split('total: ')[1]);assert lines==262
   d=dict(mode=mode,rom_sha=hashlib.sha256(rom.read_bytes()).hexdigest(),prefix_divergence=div,final_raster=lines,unprofiled='nonactive divergent state')
   record('phase_summary',**d);return d,None
  logic=symbols(rom.with_name('map-service.sym'));vid=symbols(rom.with_name('video.sym'))
  # Ensure candidate matched fixture can enter gameplay this frame, even if
  # exact input led to menu/retry. Restore public state before frame only in
  # explicitly forced diagnostic mode. Natural replay never uses POKE.
  if inject is not None and (prev[0x29]>=128 or not prev[0x2c] or prev[0x33]!=0):
   for j,val in enumerate(states[-1]['before']):s.command(f'POKE 0x{0x80+j:04x} 0x{val:02x}')
  stamp=stop_at(s,logic['Gameplay']);cpu=s.command('CPU').decode();timer=s.command('RIOT TIMER').decode()
  assert int(re.search(r'SP=([0-9a-f]{2})',cpu)[1],16)>=0xf8,cpu
  entry=peek(s,range(0x80,0xf8))
  if inject is not None:
   for j,val in enumerate(inject):
    if entry[j]!=val:s.command(f'POKE 0x{0x80+j:04x} 0x{val:02x}')
   assert peek(s,range(0x80,0xf8))==inject
   assert s.command('TV').decode().strip()==stamp,'POKE changed beam position'
  def capture(label,stamp):
   cpu=s.command('CPU').decode().strip();timer=s.command('RIOT TIMER').decode().strip()
   fr,sl,cl=map(int,re.fullmatch(r'FR=(\d+) SL=(\d+) CL=(-?\d+)',stamp).groups())
   cc=sl*228+cl
   d=dict(label=label,frame=fr,scanline=sl,colorclock=cc,beam=stamp,cpu=cpu,timer=timer,delta_cpu=None if not stages else (cc-stages[-1]['colorclock'])/3)
   if stages:assert fr==stages[0]['frame'] and cc>=stages[-1]['colorclock'],(label,stamp,stages)
   stages.append(d);record('stage',mode=mode,**d)
  capture('Gameplay',stamp)
  # Dynamic sequence, not assumed counts. The candidate may take an extra
  # step; preserve exact original actor order and observe actual path.
  labels=['MoveNPC','Touch','FinishEvents','SkipUpdate']
  if mode=='natural':labels=['SkipUpdate']
  for label in labels:capture(label,stop_at(s,logic[label]))
  for label in ['Overscan','Frame']:capture(label,stop_at(s,vid[label]))
  s.command('STEP FRAME');lines=int(s.command('TV FRAME').decode().split('total: ')[1]);after=peek(s,range(0x80,0xbb))
  s.command('SCREENSHOT '+str(out/(mode+'.png')))
  if mode=='baseline':assert lines==expected and after==states[-1]['after'],(lines,expected,after)
  else:assert lines==262,(mode,lines)
  ov=next(x for x in stages if x['label']=='Overscan');slack=(258*228-68-ov['colorclock'])/3
  d=dict(mode=mode,rom_sha=hashlib.sha256(rom.read_bytes()).hexdigest(),prefix_divergence=div,entry=entry,after=after,final_raster=lines,stages=stages,overscan_to_line258_cycles=slack,forced=inject is not None)
  record('phase_summary',**d);return d,entry
b,entry=run(base,'baseline');results['baseline']=b
c,_=run(cand,'natural');results['natural']=c
m,_=run(cand,'matched',entry);results['matched']=m
# Compare observable gameplay fields, not transient planner/stack aliases.
fields=[0,1,2,3,4,5,6,7,8,*range(0x11,0x24),0x26,0x29,0x2a,0x2b,0x2c,0x2d,0x2e,0x2f,0x30,0x31,0x32,0x33,0x3a]
diff=[(hex(0x80+i),b['after'][i],m['after'][i]) for i in fields if b['after'][i]!=m['after'][i]]
# Timer gating alone may permit a third shot step; explicitly report instead
# of silently accepting any state divergence.
record('matched_summary',witness=w,base_lines=b['final_raster'],candidate_lines=m['final_raster'],baseline_overscan=b['overscan_to_line258_cycles'],candidate_overscan=m['overscan_to_line258_cycles'],observable_diff=diff)
(out/'summary.json').write_text(json.dumps(results,indent=2))
