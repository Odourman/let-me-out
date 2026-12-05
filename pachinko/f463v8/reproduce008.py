"""Frozen PACH-007 synthetic state: exact 120-byte readback, plain/trace/control.
No production modification. At Frame PC before VSYNC the previous raster is stale;
always read completed frame after crossing the next relevant frame boundary.
"""
import json,sys,hashlib,re
from pathlib import Path
from time import monotonic
from capture import Session,BIN,record
from replay import peek
from phase import symbols
rom=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]).resolve();out.mkdir(parents=True,exist_ok=True)
variant=sys.argv[3];mode=sys.argv[4]
fixture=json.loads(Path(__file__).with_name('fixture008.json').read_text())
initial=list(fixture['before_frame_80_f7']);buttons=set(fixture['buttons'])
if variant=='neutral':buttons=set()
if variant=='upfire':buttons={'UP','FIRE'}
if variant=='nofire':buttons={'LEFT','UP'}
if variant=='quotaidle':initial[0xa6-0x80]=4
data=rom.read_bytes();sha=hashlib.sha256(data).hexdigest()
assert sha in (fixture['rom'],'df1ff4137367feed9d83ac02d6e424190db39fd19790b7b66f7190407c2454e2','0a0d69ff16250e5ffc829644cf586bc6dd0e2a6777a887ee854001b56a2dd9d6')
assert len(data)==16384 and len(initial)==120
vi=symbols(rom.with_name('video.sym'));sy=symbols(rom.with_name('map-service.sym'))
labels={}
for k,v in sy.items():
 if int(v,16)>=0xf000:labels.setdefault(int(v,16),[]).append(k)
def tv(s):
 raw=s.command('TV').decode().strip();fr,sl,cl=map(int,re.fullmatch(r'FR=(\d+) SL=(\d+) CL=(-?\d+)',raw).groups());return [fr,sl,cl,sl*228+cl]
def bankmatch(s,addr,bank):
 off=bank*4096+(addr&4095);return bytes(peek(s,range(addr,addr+8)))==data[off:off+8]
def stop(s,label,table,bank,minsl=0):
 addr=int(table[label],16);s.command('CLEAR BREAKS');s.command(f'BREAK PC 0x{addr:04x}')
 for _ in range(60):
  s.command('RUN');t=tv(s)
  if t[1]>=minsl and (bankmatch(s,addr,bank) or (bank==0 and bankmatch(s,addr,3))):
   s.command('CLEAR BREAKS');return t
 raise RuntimeError(label)
def budget(s):
 t=tv(s);timer=s.command('RIOT TIMER').decode().strip();m=re.search(r'INTIM=0x([\da-f]+) remn=0x([\da-f]+).*TIMINT=(\w+)',timer,re.I);v,r=int(m[1],16),int(m[2],16);expired=m[3]=='true'
 return dict(tv=t,timer=timer,expired=expired,until_zero=None if expired else ((v-1)*64+r if v else 0),until_underflow=None if expired else v*64+r,margin_sl258=(258*228-68-t[3])/3)
with Session([str(BIN),'HEADLESS',str(rom)],'pachinko-008',session_limit=180) as s:
 s.receive(monotonic()+15);assert 'v0.57.2' in s.command('VERSION REVISION').decode();assert s.command('CARTRIDGE MAPPER').decode().strip()=='F6'
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE')
 # Both video banks have identical Frame entry; exact observed bank bytes.
 addr=int(vi['Frame'],16);s.command(f'BREAK PC 0x{addr:04x}');s.command('RUN');s.command('CLEAR BREAKS')
 entry=tv(s);cpu=s.command('CPU').decode().strip();assert 'SP=ff' in cpu.lower().replace('sp=','SP=') or 'SP=ff' in cpu
 assert bankmatch(s,addr,0) or bankmatch(s,addr,3)
 for a,v in enumerate(initial,0x80):s.command(f'POKE 0x{a:04x} 0x{v:02x}')
 assert peek(s,range(0x80,0xf8))==initial
 for b in ('LEFT','UP','DOWN','RIGHT','FIRE'):s.command('STICK LEFT '+('' if b in buttons else 'NO')+b)
 wait=None;over=None;spmin=None;trace=[]
 if mode=='plain':
  s.command('STEP FRAME');start=tv(s)
  assert start[0]==entry[0]+1,start
 else:
  stop(s,'WaitBlank',vi,0);wait=budget(s)
  stop(s,'Gameplay',sy,2,230)
  spmin=255
  for i in range(5000):
   t=tv(s);cpu_now=s.command('CPU').decode().strip();pc=int(re.search(r'PC=([0-9a-f]+)',cpu_now,re.I)[1],16);sp=int(re.search(r'SP=([0-9a-f]+)',cpu_now,re.I)[1],16);spmin=min(sp,spmin)
   row=dict(i=i,tv=t,pc=pc,cpu=cpu_now,prompt=s.last_prompt,labels=labels.get(pc,[]))
   if pc==int(vi['Overscan'],16) and (bankmatch(s,pc,0) or bankmatch(s,pc,3)):
    over=budget(s);row['labels']=['Overscan'];row['budget']=over;trace.append(row);break
   if any(x in row['labels'] for x in ('Gameplay','ArcadeAudioTick','DeathTicks','F44CheckPoint','ShotTarget','F462ExactTarget','F462EnvelopeFound','F462PointFull','F462PointTarget','HitPoint','F44ShotSubstep','MoveNPC','HitBox','TryMove','FRetry','Touch','FinishEvents','SkipUpdate')):
    row['timer']=s.command('RIOT TIMER').decode().strip()
   trace.append(row);s.command('STEP INSTRUCTION')
  else:raise RuntimeError('instruction cap')
  (out/'instructions.jsonl').write_text(''.join(json.dumps(x)+'\n' for x in trace))
 s.command('STEP FRAME');end=tv(s);assert end[0]==entry[0]+2,(entry,end)
 raster=int(s.command('TV FRAME').decode().split('total: ')[1]);post=peek(s,range(0x80,0xf8))
 s.command('SCREENSHOT '+str(out/'completed.png'))
d=dict(sha=sha,fixture='LMO-PACH-008',kind='synthetic RAM injection',variant=variant,mode=mode,entry=entry,initial=initial,input=sorted(buttons),wait=wait,over=over,spmin=spmin,end=end,raster=raster,post=post)
(out/'summary.json').write_text(json.dumps(d,indent=2));record('p4_008_summary',**d)
# Preserve a negative outcome as a successful reproduction, not a product PASS.
if sha==fixture['rom'] and variant=='exact':
 assert raster==fixture['original']['raster']
 public=[0,1,2,3,4,5,6,7,8,16,*range(17,21),*range(22,26),*range(27,31),*range(32,36),38,41,42,43,44,45,46,47,48,49,50,51,58]
 assert all(post[i]==fixture['original']['post'][i] for i in public)
else:
 assert raster==262,raster
