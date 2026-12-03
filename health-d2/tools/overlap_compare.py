"""Compare actual D1 call-site and D2 inline instruction paths for all modular deltas."""
import sys,re,json,collections
from pathlib import Path
sys.path.insert(0,'/tmp/health-py65')
from py65.devices.mpu6502 import MPU
class Bus:
 def __init__(self,rom):self.rom=rom;self.ram=[0]*128
 def __getitem__(self,a):
  a &=8191
  if a>=4096:return self.rom[8192+(a&4095)]
  return self.ram[a&127]
 def __setitem__(self,a,v):self.ram[a&127]=v&255
cases=[]
for arg in sys.argv[1:]:
 p=Path(arg);r=p.read_bytes();sy={q[0]:int(q[1],16) for l in (p.parent/'map-service.sym').read_text().splitlines() if len(q:=l.split())>=2 and re.fullmatch('[0-9a-f]{4}',q[1])};code=r[8192:12288]
 if 'Overlap' in sy:
  pattern=bytes([0x20,sy['Overlap']&255,sy['Overlap']>>8]);off=code.find(pattern,sy['NpcOverlapLoop']-0xf000)
 else:off=code.find(bytes.fromhex('a58c38f591186907c90f'),sy['NpcOverlapLoop']-0xf000)
 assert 0<=off-(sy['NpcOverlapLoop']-0xf000)<24
 b=Bus(r);c=MPU(memory=b);cases.append((sy,off+0xf000,b,c))
hist=collections.Counter();flagdiff=collections.Counter();writes=0
for dx in range(256):
 for dy in range(256):
  outcomes=[]
  for sy,start,b,c in cases:
   b.ram=[0]*128;b[0x8c]=dx;b[0x8d]=dy;c.pc=start;c.sp=0xfd;c.x=0;c.y=0x5a;c.a=0x80;c.p=0x24;c.processorCycles=0
   while c.pc not in (sy['NpcOverlapNext'],sy['TryAnother']):c.step()
   assert c.x==0 and c.y==0x5a and c.sp==0xfd
   assert b.ram[:124]==[dx if i==12 else dy if i==13 else 0 for i in range(124)]
   result=c.pc==sy['TryAnother'];assert result==(((dx+7)&255)<15 and ((dy+8)&255)<17)
   outcomes.append((result,c.processorCycles,c.p&1,c.a))
  assert outcomes[0][0]==outcomes[1][0] and outcomes[0][3]==outcomes[1][3]
  hist[(outcomes[0][1],outcomes[1][1])]+=1;flagdiff[(outcomes[0][2],outcomes[1][2])]+=1
print(json.dumps({'pairs':65536,'equal_outcomes':65536,'X_Y_SP_preserved':True,'nonstack_RAM_preserved':True,'carry_pairs':{str(k):v for k,v in flagdiff.items()},'cycle_pairs_D1_D2':{str(k):v for k,v in hist.items()},'carry_note':'Carry deliberately differs at path exit; source liveness reviewed, not a byte-identical flag claim.'}))
