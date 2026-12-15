"""MODEL_ONLY: bank 2 actual 6502 instructions for committed life gate."""
import json,hashlib
from pathlib import Path
from py65.devices.mpu6502 import MPU
rom=Path('build-recovery/let-me-out.bin').read_bytes();assert hashlib.sha256(rom).hexdigest()=='34af246f12042807bc3ebc82d20a3e0a2751a081b12f0d242c1df6b70f5fc64b'
mem=[0]*65536;mem[0xf000:]=rom[8192:12288];cpu=MPU(memory=mem);cases=0
def bcd(n):return (n//10)*16+n%10
for score in range(65536):
 g=score//500
 for old in (0,g,min(131,g+1)):
  mem[0xe0]=bcd(score%100);mem[0xe1]=bcd(score//100%100);mem[0xe2]=bcd(score//10000);mem[0xe3]=old;mem[0xac]=3
  cpu.pc=0xf9a8;cpu.sp=0xfd;cpu.p=0x20;mem[0x1fe]=0xff;mem[0x1ff]=1
  for _ in range(100):
   if cpu.pc in (0x0200,0xfa6e):break
   cpu.step()
  else:raise AssertionError(('no exit',score,old,cpu.pc))
  assert mem[0xe3]==max(old,g) and mem[0xac]==3+max(0,g-old),(score,old,g,mem[0xe3],mem[0xac])
  assert (cpu.pc==0xfa6e)==(g>old),(score,old,cpu.pc);cases+=1
result={'rom_sha256':hashlib.sha256(rom).hexdigest(),'routine':'bank2:$f9a8 ArcadeLifeCheck -> $fe34','scores':65536,'cases':cases,'mismatches':0,'limits':'MODEL_ONLY: synthetic BCD, valid gates 0..131, no Atari bus, no score event sequence, no timing, sound routine intercepted at entry.'}
Path('gate-rom-model.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
