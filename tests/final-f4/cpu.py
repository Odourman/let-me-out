"""Execute actual 6502 assembled routines in the two ROM banks. CPU only."""
import sys,re,json,collections,hashlib
from pathlib import Path
from py65.devices.mpu6502 import MPU
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'rom/fullgame'))
from map_bank import load_maps
from build import HERE,ROOT as PROJECT
from prove_progression import walkable
p=Path(sys.argv[1]);rom=(p/'let-me-out.bin').read_bytes()
maps=list(load_maps(PROJECT,HERE).values())
def sym(name):
 return {w[0]:int(w[1],16) for l in (p/(name+'.sym')).read_text().splitlines() if len(w:=l.split())>=2 and re.fullmatch('[0-9a-f]{4}',w[1])}
for bank,name in ((1,'logic'),(2,'map-service')):
 s=sym(name);m=MPU();mem=m.memory;mem[0xf000:0x10000]=list(rom[bank*4096:(bank+1)*4096])
 def call(label,x=None,y=None):
  m.pc=s[label];m.sp=0xfd;mem[0x1fe]=0xff;mem[0x1ff]=0x01
  if x is not None:m.x=x
  if y is not None:m.y=y
  n=0
  while m.pc!=0x200:
   m.step();n+=1
   assert n<5000,(label,hex(m.pc))
  assert m.sp==255,(label,m.sp)
 mem[s['RandomState']]=1;mem[s['RNGHi']]=0
 states=set()
 for _ in range(65535):
  call('Random')
  z=mem[s['RandomState']]+256*mem[s['RNGHi']]
  assert z and z not in states
  states.add(z)
 assert z==1
 joints=collections.Counter();accepted=set()
 for _ in range(64512):
  call('ChooseCarrier');z=mem[s['RandomState']]+256*mem[s['RNGHi']]
  assert 1<=z<=0xfc00 and z not in accepted
  accepted.add(z)
  mem[0x9f]=0x69
  call('InitForms')
  ids=tuple((mem[0x9b+i]>>2)&3 for i in range(4));carrier=mem[0xae]
  assert carrier<4 and mem[0x9f]==0x69
  joints[(*ids,carrier)]+=1
 assert len(joints)==1024 and set(joints.values())=={63}
 spawn=0
 for room in range(4 if bank==2 else 1):
  for seed in range(1,257):
   mem[s['RandomState']]=seed&255;mem[s['RNGHi']]=(seed>>8)^0xa7;mem[0xba]=room
   mem[0xa4]=255;mem[0x95]=99;mem[0x9a]=99;mem[0x9f]=99
   call('InitRoom');call('InitForms')
   assert mem[0xa0:0xa5]==[255,255,255,255,0] and mem[0xae]<4
   assert not any(mem[i] for i in (0x95,0x9a,0x9f))
   coords=list(zip(mem[0x91:0x95],mem[0x96:0x9a]));player=(mem[0x80],mem[0x81])
   assert all(walkable(maps[room],q) for q in coords),(room,coords)
   assert all(abs(a[0]-b[0])>=8 or abs(a[1]-b[1])>=9 for i,a in enumerate([player,*coords]) for b in [player,*coords][i+1:]),(room,coords,player)
   spawn+=1
 result=dict(bank=bank,lfsr_states=len(states),accepted=len(accepted),joint_outcomes=len(joints),multiplicity=63,spawn_cases=spawn)
 if bank==2:
  # Read actual scheduler on dead actors, which leaves collision irrelevant.
  # Exactly one idle phase, no fifth Actor assignment. Execute actual stride
  # routine with same FrameClock for every scheduled actor, all phases.
  cases=0
  for start in range(60):
   for quota in range(5):
    for tier,hunt,dist in [(0,0,12),(0,1,20),(4,1,30),(8,1,40)]:
     mem[0xa0:0xa5]=[0]*5;mem[0xa6]=quota;mem[0x88]=hunt;mem[0xa9]=tier
     d=[0]*4;calls=[0]*4
     for i in range(60):
      clock=(start+i)%60;mem[0x90]=clock;mem[0xa5]=0x77;q=mem[0xa6]
      call('UpdateNpc')
      assert mem[0xa6]==(q+1)%5
      if q==4:assert mem[0xa5]==0x77;continue
      assert mem[0xa5]==q
      call('AggressiveStride',y=0)
      d[q]+=1+m.y//4;calls[q]+=1
     assert d==[dist]*4 and calls==[12]*4,(start,quota,tier,hunt,d,calls)
     cases+=1
  result['cadence_cases']=cases
 print(json.dumps(result))
