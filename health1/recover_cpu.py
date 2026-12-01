"""Actual assembled CPU-only checks; not TIA or independent verification."""
import sys,json,time,collections
from pathlib import Path
sys.path.insert(0,'/tmp/health-py65');sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'rom/fullgame'))
from py65.devices.mpu6502 import MPU
from phase import symbols
out=Path(sys.argv[1]);baseline=out/'baseline.bin';candidate=out/'candidate.bin'
def make(rom,sym):
 c=MPU();c.memory[0xf000:]=rom.read_bytes()[8192:12288];return c,symbols(sym)
def call(c,s,label,a=0):
 c.pc=int(s[label],16);c.sp=0xfd;c.p=0x25;c.a=a;c.memory[0x1fe]=0xff;c.memory[0x1ff]=1;t=c.processorCycles
 for _ in range(1500):
  c.step()
  if c.pc==0x200:return c.processorCycles-t
 raise RuntimeError(label)
old,os=make(baseline,out/'baseline-map-service.sym');new,ns=make(candidate,out/'map-service.sym')
maximum=[0,0];gain=[999,-999];cases=0
for room in range(4):
 for y in range(256):
  for x in range(256):
   values=[];cost=[]
   for k,(c,s) in enumerate([(old,os),(new,ns)]):
    c.memory[0x8c]=x;c.memory[0x8d]=y;c.memory[0x8e]=0xa5;c.memory[0xd9]=0;c.memory[0xda]=0xf9+room
    cost.append(call(c,s,'HitBox'));values.append(c.p&1);maximum[k]=max(maximum[k],cost[-1]);assert c.memory[0x8e]==0xa5
   assert values[0]==values[1],(room,x,y,values)
   d=cost[0]-cost[1];gain=[min(gain[0],d),max(gain[1],d)];cases+=1
r={'kind':'CPU_ONLY_NOT_TIA','collision_cases':cases,'collision_mismatches':0,'max_cycles':maximum,'savings_range':gain}
carrier=[];spawn=[];oldcost=[]
for a in range(256):
 carrier.append(call(new,ns,'HealthCarrierModulo',a));assert new.memory[0xae]==a%5
 spawn.append(call(new,ns,'HealthSpawnModulo',a));assert new.a==new.y==a%7
 oldcost.append(call(old,os,'CarrierModulo',a));assert old.memory[0xae]==a%5
r.update(mod5_cycles=[min(carrier),max(carrier)],old_mod5_cycles=[min(oldcost),max(oldcost)],mod7_cycles=[min(spawn),max(spawn)])
seen=set();joint=collections.Counter();new.memory[0xad]=1;new.memory[0xe4]=0
for i in range(65535):
 call(new,ns,'Random');n=new.memory[0xad]+256*new.memory[0xe4];assert n and n not in seen;seen.add(n)
 if n<=61440:
  a=new.memory[0xad]+new.memory[0xe4];a=(a&255)+(a>>8);call(new,ns,'HealthCarrierModulo',a);who=new.memory[0xae]
  for k in range(5):new.memory[0x9b+k]=k&3
  call(new,ns,'InitForms');forms=tuple((new.memory[0x9b+k]>>2)&3 for k in range(5));assert all(new.memory[0x9b+k]&3==k&3 for k in range(5));joint[(forms,who)]+=1
assert len(joint)==5120 and set(joint.values())=={12}
r.update(assembled_period=len(seen),accepted_states=sum(joint.values()),joint_outcomes=len(joint),joint_frequency=list(set(joint.values())))
new.memory[0xaa]=255;new.memory[0xab]=255;new.memory[0xe0]=0x35;new.memory[0xe1]=0x55;new.memory[0xe2]=6;new.memory[0xe3]=0x66
call(new,ns,'AddScore',15);r['overflow_fixture']={'binary':new.memory[0xaa]+256*new.memory[0xab],'bcd':[new.memory[q] for q in [0xe0,0xe1,0xe2]]}
(out/'CPU_SUMMARY.json').write_text(json.dumps(r,indent=2));print(json.dumps(r))
