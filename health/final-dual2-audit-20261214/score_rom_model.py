"""MODEL_ONLY: run bank-2 score routines with py65, not a 2600 emulator."""
import hashlib,json
from pathlib import Path
from py65.devices.mpu6502 import MPU
rom=Path('build-recovery/let-me-out.bin').read_bytes()
assert hashlib.sha256(rom).hexdigest()=='34af246f12042807bc3ebc82d20a3e0a2751a081b12f0d242c1df6b70f5fc64b'
mem=[0]*65536;mem[0xf000:]=rom[8192:12288];cpu=MPU(memory=mem)
def bcd2(n): return ((n//10)<<4)|(n%10)
def put(n):mem[0xa4]=bcd2(n%100);mem[0xf7]=bcd2(n//100%100);mem[0xc7]=n//10000
def get():
 def un(x):return 10*(x>>4)+(x&15)
 return un(mem[0xa4])+100*un(mem[0xf7])+10000*un(mem[0xc7])
def call(addr):
 cpu.pc=addr;cpu.sp=0xfd;cpu.p=0x20;mem[0x1fe]=0xff;mem[0x1ff]=0x01
 for _ in range(500):
  if cpu.pc==0x0200:return
  cpu.step()
 raise AssertionError(('not returned',hex(addr),hex(cpu.pc)))
for n in range(65536):
 put(n);call(0xf2ea);got=get();assert got==min(65535,n+120),(n,'add',got)
 put(n);call(0xfaad);got=get();assert got==max(0,n-60),(n,'kill',got)
 put(n);call(0xf96e);binary=mem[0xaa]+256*mem[0xab]
 assert binary==n and (mem[0xe0],mem[0xe1],mem[0xe2])==(bcd2(n%100),bcd2(n//100%100),n//10000),(n,'commit',binary)
result={'rom_sha256':hashlib.sha256(rom).hexdigest(),'routines':{'SFAdd120':'bank2:$f2ea','F47KillPreview':'bank2:$faad','F47Commit':'bank2:$f96e'},'initial_scores':65536,'calls':196608,'mismatches':0,'limits':'MODEL_ONLY: py65 instruction emulation on synthetic RAM, does not emulate Atari hardware, bank switches, reachable event ordering, timing or rollback.'}
Path('score-rom-model.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
