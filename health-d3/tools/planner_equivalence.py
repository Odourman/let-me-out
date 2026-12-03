"""D2/D3 actual assembled 6502/F6 planner differential; CPU only, not TIA."""
import sys,re,json,random,hashlib,collections
from pathlib import Path
sys.path.insert(0,'/tmp/health-py65')
from py65.devices.mpu6502 import MPU
def sym(p):
 return {w[0]:int(w[1],16) for l in p.read_text().splitlines() if len(w:=l.split())>=2 and re.fullmatch('[0-9a-f]{4}',w[1])}
base,new=map(Path,sys.argv[1:3])
old=(base/'let-me-out.bin').read_bytes();d3=(new/'let-me-out.bin').read_bytes()
assert len(old)==len(d3)==16384
assert hashlib.sha256(old).hexdigest()=='55ca3e615b7f21237c038da0dda990fe4b371c091e516d05bea957adb57c67e7'
assert old[8192:12288]==d3[8192:12288],'bank 2 simulation must remain byte-identical'
sy=sym(base/'map-service.sym')
v0=sym(base/'video.sym');v3=sym(base/'room-video.sym')
class Bus:
 def __init__(self,rom,ram,bank): self.rom=rom;self.ram=ram.copy();self.other=[0]*4096;self.bank=bank;self.switch=[]
 def __getitem__(self,a):
  a &=8191
  if a>=4096:
   if 0x1ff6<=a<=0x1ff9:self.bank=a-0x1ff6
   return self.rom[self.bank*4096+(a&4095)]
  if a&0x280==0x80:return self.ram[a&127]
  return self.other[a]
 def __setitem__(self,a,v):
  a &=8191
  if a>=4096:
   if 0x1ff6<=a<=0x1ff9:self.bank=a-0x1ff6;self.switch.append(self.bank)
  elif a&0x280==0x80:self.ram[a&127]=v&255
  else:self.other[a]=v&255
protected=[*range(0x80,0x89),0x90,*range(0x91,0xa5),0xa6,0xa9,*range(0xaa,0xb4),0xba,0xc8,0xcf,0xd6,0xdf,*range(0xe0,0xe5),0xf6,0xf7]
def run(rom,ram,target):
 bank=3 if ram[0xba-0x80]>=2 else 0
 b=Bus(rom,ram,bank);m=MPU(memory=b);m.pc=(v3 if bank==3 else v0)['FinalPlanCall'];m.sp=0xfd;m.p=0x24
 b[0x1fe]=0x34;b[0x1ff]=0x12
 n=0;low=m.sp
 while m.pc!=0x1235:
  m.step();n+=1;low=min(low,m.sp)
  assert n<5000,(target,hex(m.pc),b.bank)
 assert b.bank==bank and m.sp==255,(target,b.bank,m.sp)
 assert b.switch==[target,bank],(target,b.switch)
 assert all(b[a]==ram[a-0x80] for a in protected),(target,'protected RAM changed')
 count=b[sy['PlanCount']]
 assert 0<=count<=6,count
 q={}
 for k in ('QueueY','FineQueue','DelayQueue'):
  q[k]=[b[sy[k]+i] for i in range(count+1)]
 for k in ('QueueX','QueueLo','QueueHi','QueueColor'):
  q[k]=[b[sy[k]+i] for i in range(count)]
 q.update({k:b[sy[k]] for k in ('PlanCount','P0InitialX','P0InitialColor','P0Ptr')})
 q['P0PtrHi']=b[sy['P0Ptr']+1]
 if not count:q['QueueY1']=b[sy['QueueY']+1]
 return q,m.processorCycles,255-low
fixture=json.loads(Path('health-d3/evidence/fixture-legality.json').read_text())['initial_ram_80_bf']+[0]*64
rng=random.Random(7373975215);stats=collections.defaultdict(list);exact=None
for i in range(12001):
 if i==0:ram=fixture
 else:
  ram=[rng.randrange(256) for _ in range(128)]
  ram[0]=rng.randrange(4,149);ram[1]=rng.randrange(0,168);ram[2]=rng.randrange(256);ram[4]=rng.randrange(2);ram[5]=rng.randrange(4,149);ram[6]=rng.randrange(8,168)
  ram[0x10]=rng.randrange(60);ram[0x3a]=rng.randrange(4);ram[0x2e]=rng.randrange(5);ram[0x2f]=rng.randrange(3)
  ram[0x30]=rng.randrange(4,149);ram[0x31]=rng.randrange(8,160)
  for j in range(5):
   ram[0x11+j]=rng.randrange(4,149);ram[0x16+j]=rng.randrange(8,160);ram[0x1b+j]=rng.randrange(32);ram[0x20+j]=rng.choice((0,0,1,12,13,24,255,255,255))
  if ram[0x2f]==1:ram[0x20+ram[0x2e]]=0
 a,ac,ast=run(old,ram,2);b,bc,bst=run(d3,ram,1)
 assert a==b,dict(case=i,initial=ram,old=a,new=b)
 assert ast==bst,(i,ast,bst)
 stats[a['PlanCount']].append(ac-bc)
 if i==0:exact=dict(d2_cycles=ac,d3_cycles=bc,saved=ac-bc,stack=ast,output=a)
assert exact['saved']>100,exact
summary={str(k):dict(cases=len(v),minimum=min(v),maximum=max(v),mean=sum(v)/len(v)) for k,v in sorted(stats.items())}
print(json.dumps(dict(test='actual6502_F6_planner_differential',cases=12001,exact=exact,by_queue_count=summary,sha256=hashlib.sha256(d3).hexdigest(),scope='CPU-only; random geometries not claimed naturally reachable'),indent=2))
