"""Execute frozen planner bytes on py65. CPU accounting, no TIA/frame claim."""
import sys,re,json,collections
from pathlib import Path
sys.path.insert(0,'/tmp/health-py65')
from py65.devices.mpu6502 import MPU
rom=Path(sys.argv[1]).read_bytes();sy={p[0]:int(p[1],16) for l in (Path(sys.argv[1]).parent/'map-service.sym').read_text().splitlines() if len(p:=l.split())>=2 and re.fullmatch('[0-9a-f]{4}',p[1])}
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
r=[json.loads(l) for l in Path('health-d2/evidence/budget-fixtures.jsonl').open() if '"event": "budget_fixture"' in l];failed=next(x for x in r if x['expired']);v=failed['initial'];b=Bus();b.ram[:64]=v
for case,patch in [('failed',{}),('no-key',{0xaf:0}),('no-shot',{0x84:0})]:
 b=Bus();b.ram[:64]=v
 for a,x in patch.items():b[a]=x
 c=MPU(memory=b);c.pc=sy['Plan'];c.sp=0xfd;c.p=0x24;counts=collections.Counter();n=0
 watches={sy[k]:k for k in ('SortScan','SortNext','PlanPosition','PlanMeasure','ReserveLoop','PlanRefine','PlanFinish','PlanDone')}
 while c.pc!=sy['FinalPlanReturn']:
  if c.pc in watches:counts[watches[c.pc]]+=1
  c.step();n+=1;assert n<10000 and b.bank==2
 print(json.dumps(dict(case=case,planner_cycles=c.processorCycles,instructions=n,counts=dict(counts),plan_count=b[sy['PlanCount']],queue_y=[b[sy['QueueY']+i] for i in range(6)])))
