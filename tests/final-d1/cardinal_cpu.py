"""Developer CPU domain regression: execute actual stride and indexed movement instructions.
CPU-only, not TIA timing or natural play. Compare D's known negative with D1."""
import sys,re,json
from pathlib import Path
sys.path.insert(0,'/tmp/health-py65')
from py65.devices.mpu6502 import MPU
rom=Path(sys.argv[1]).read_bytes()
negative=sys.argv[2]=='D'
sy={p[0]:int(p[1],16) for l in (Path(sys.argv[1]).parent/'map-service.sym').read_text().splitlines() if len(p:=l.split())>=2 and re.fullmatch('[0-9a-f]{4}',p[1])}
class Bus:
 def __init__(self):self.ram=[0]*128;self.other=[0]*4096;self.bank=2
 def __getitem__(self,a):
  a &=8191
  if a>=4096:
   if 0x1ff6<=a<=0x1ff9:self.bank=a-0x1ff6
   return rom[self.bank*4096+(a&4095)]
  if a&0x280==0x80:return self.ram[a&127]
  return self.other[a]
 def __setitem__(self,a,v):
  a &=8191
  if a>=4096:
   if 0x1ff6<=a<=0x1ff9:self.bank=a-0x1ff6
  elif a&0x280==0x80:self.ram[a&127]=v&255
  else:self.other[a]=v&255
b=Bus();c=MPU(memory=b)
def signed(v):return v if v<128 else v-256
dirs=[(1,0),(0,1),(-1,0),(0,-1)]
x=sy['CardinalX'];y=sy['CardinalY']
assert [signed(b[x+i]) for i in range(16)]==[dx*s if not(negative and s==4 and d==3) else -1 for s in range(1,5) for d,(dx,dy) in enumerate(dirs)]
assert [signed(b[y+i]) for i in range(16)]==[dy*s for s in range(1,5) for dx,dy in dirs]
# Execute TryMove from real bank2 instruction bytes until HitBox entry.
# At that point actual TX/TY and Y index are produced by stride and ADC table reads.
count=bad=0;indices=set();maxcycles=0
for tier in range(12):
 for hunt in (0,1):
  for phase in range(60):
   for d,(dx,dy) in enumerate(dirs):
    for actor in range(5):
     b.bank=2;c.pc=sy['TryMove'];c.sp=0xfb;c.p=0x24;c.processorCycles=0
     for k,v in [('Actor',actor),('TryDir',d),('Hunt',hunt),('CapStart',tier),('FrameClock',phase)]:b[sy[k]]=v
     b[sy['NX']+actor]=80;b[sy['NY']+actor]=80
     n=0
     while c.pc!=sy['HitBox']:
      c.step();n+=1
      assert n<100 and b.bank==2,(c.pc,n)
     stride=1 if not hunt else ((1 if phase%3==0 else 2) if tier<4 else (2+(phase%2)) if tier<8 else (4 if phase%3==0 else 3))
     idx=(stride-1)*4+d
     assert c.y==idx,(tier,hunt,phase,d,c.y,idx)
     actual=(b[sy['TX']]-80,b[sy['TY']]-80)
     expected=(dx*stride,dy*stride)
     if actual!=expected:
      assert negative and idx==15 and actual==(-1,-4),(tier,phase,d,actual,expected)
      bad+=1
     indices.add(idx);count+=1;maxcycles=max(maxcycles,c.processorCycles)
assert indices==set(range(16))
assert bad==(400 if negative else 0),(count,bad)
print(json.dumps(dict(test='actual6502_stride_and_indexed_ADC',cases=count,indices=sorted(indices),bad=bad,max_cycles_to_hitbox=maxcycles,negative=negative)))
