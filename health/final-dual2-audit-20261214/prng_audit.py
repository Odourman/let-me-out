"""MODEL_ONLY: exhaustive transition/domain enumeration of Dual2 PRNG."""
from collections import Counter
from pathlib import Path
import json, hashlib
rom=Path('build-recovery/let-me-out.bin').read_bytes()
assert hashlib.sha256(rom).hexdigest()=='34af246f12042807bc3ebc82d20a3e0a2751a081b12f0d242c1df6b70f5fc64b'
assert rom[8192+0xb6:8192+0xc5] == bytes.fromhex('46e466ad9006a5e449b485e4a5ad60')
def step(v):
 hi,lo=v>>8,v&255
 return (((hi>>1)^(0xb4 if lo&1 else 0))<<8)|((lo>>1)|((hi&1)<<7))
assert step(0)==0
seen=set();x=1
while x not in seen:seen.add(x);x=step(x)
assert x==1 and len(seen)==65535
accepted=[v for v in seen if v<=0xfc00];assert len(accepted)==64512
joint=Counter(((v>>8)&3,v&255) for v in accepted);assert len(joint)==1024 and set(joint.values())=={63}
seeds=[]
for t in range(256):
 lo=(t^0x6d) or 0x6d;s=((lo^0xa7)<<8)|lo;assert s in seen;seeds.append(s)
result={'transition_states':65536,'zero_fixed':True,'nonzero_cycle_length':65535,'accepted_states':64512,'joint_carrier_low_byte_classes':1024,'occurrences_per_class':63,'distinct_initial_states':len(set(seeds)),'limits':'MODEL_ONLY; cycle-wide joint frequencies do not prove room-start distribution or independence.'}
Path('prng-result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
