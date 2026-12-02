import sys,re,json,collections
from pathlib import Path
sys.path.insert(0,'/tmp/health-py65')
from py65.devices.mpu6502 import MPU
r=Path(__file__).parent
rom=(r/'official.bin').read_bytes()
sy={p[0]:int(p[1],16) for l in (r/'build1/map-service.sym').read_text().splitlines() if len(p:=l.split())>=2 and re.fullmatch('[0-9a-f]{4}',p[1])}
class Bus:
 def __init__(self):self.ram=[0]*128;self.other=[0]*4096;self.bank=2;self.hot=[]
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
   if 0x1ff6<=a<=0x1ff9:self.bank=a-0x1ff6;self.hot.append((a,self.bank))
  elif a&0x280==0x80:self.ram[a&127]=v&255
  else:self.other[a]=v&255
b=Bus();c=MPU(memory=b)
def call(label,A=0,X=0,Y=0):
 b.bank=2;c.pc=sy[label];c.sp=253;c.a=A;c.x=X;c.y=Y;c.p=0x24;b[0xfe]=0xff;b[0xff]=1;c.processorCycles=0;n=0;low=c.sp
 while c.pc!=0x200:
  c.step();n+=1;low=min(low,c.sp)
  assert n<10000,(label,c.pc)
 return c.processorCycles,255-low
s=1;seen=set();joint=collections.Counter();maxrej=0;maxcy=0;worst=None
for _ in range(65535):
 b[0xad]=s&255;b[0xe4]=s>>8
 call('Random');nxt=b[0xad]+256*b[0xe4];assert nxt==(s>>1)^(0xb400 if s&1 else 0);seen.add(nxt)
 b[0xad]=s&255;b[0xe4]=s>>8
 cy,depth=call('ChooseCarrier');acc=b[0xad]+256*b[0xe4];assert 1<=acc<=0xf000 and b[0xae]==acc%5
 if cy>maxcy:maxcy=cy;worst=s
 if 1<=s<=0xf000:
  b[0xad]=s&255;b[0xe4]=s>>8
  call('InitForms');f=tuple((b[0x9b+i]>>2)&3 for i in range(5));assert f==tuple((s>>(2*(4-i)))&3 for i in range(5));joint[f,s%5]+=1
 s=nxt
assert len(seen)==65535 and s==1 and len(joint)==5120 and set(joint.values())=={12}
print(json.dumps(dict(test='actual6502_RNG',cycle=len(seen),accepted=61440,joint=len(joint),multiplicity=12,max_choose_cycles=maxcy,worst_start=worst)))
# Execute original overlap predicate for all modular displacement pairs.
for dx in range(256):
 for dy in range(256):
  b[0x8c]=dx;b[0x8d]=dy;b[0x91]=0;b[0x96]=0
  call('Overlap');expected=((dx+7)&255)<15 and ((dy+8)&255)<17;assert bool(c.p&1)==expected
print(json.dumps(dict(test='actual6502_overlap',pairs=65536,inline_equivalent=True)))
# Score awards: BCD/native agreement, cap, life gate once, floor handled by ShotTarget.
for n in (0,450,485,495,500,1450,1490,64500,65520,65535):
 for add in (15,50,100):
  st=f'{n:06d}';b[0xaa]=n&255;b[0xab]=n>>8
  for a,v in zip((0xe0,0xe1,0xe2),(int(st[4:6],16),int(st[2:4],16),int(st[:2],16))):b[a]=v
  b[0xe3]=0x66;b[0xac]=3
  call('AddScore',A=add);expect=min(65535,n+add);assert b[0xaa]+256*b[0xab]==expect
  actual=sum(((b[a]>>4)*10+(b[a]&15))*100**i for i,a in enumerate((0xe0,0xe1,0xe2)));assert actual==expect,(n,add,actual)
print(json.dumps(dict(test='actual6502_score',cases=33)))
