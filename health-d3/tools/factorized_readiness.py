"""Offline allocation, selection equivalence and exact interval model. No candidate ROM."""
import json,hashlib
from pathlib import Path
r=Path(__file__).resolve().parents[1];inv=json.loads((r/'evidence/inventory-details.json').read_text());gaps=[(int(g['start'],16),int(g['end'],16)+1) for g in inv['banks'][1]['gaps']]
plan=[('CountBase',0xf0d9,32),('Third',0xfbba,60),('Rank',0xfc96,100),('SelectRows0to3',0xf680,128),('SelectRow4',0xf900,32),('RowLowHigh',0xfa88,10),('helper_capacity',0xf400,96)]
for _,a,n in plan:assert any(lo<=a and a+n<=hi for lo,hi in gaps),(hex(a),n)
count=[(m.bit_count()-1)*20 if m else 255 for m in range(32)];third=[c//3 for c in range(60)];rank=[p%n for n in range(1,6) for p in range(20)];select=[[([i for i in range(5) if m>>i&1]+[0]*5)[k] for m in range(32)] for k in range(5)]
checks=0
for c in range(60):
 for m in range(32):
  actual=select[rank[count[m]+third[c]]][m] if m else c%5
  expected=[i for i in range(5) if m>>i&1][(c//3)%m.bit_count()] if m else c%5
  assert actual==expected;checks+=1
setup=[]
for y in range(176):
 s=y-2
 while s>=9 and s%8 not in range(1,5):s-=1
 setup.append(s if s>=9 else 0)
# 8 phases, 32 relative Y values each, packed one bit each.
maskbytes={};pairchecks={}
for h in (9,7):
 rows=[]
 for phase in range(8):
  y=64+phase;bits=0
  for d in range(-16,16):
   z=y+d;bits|=int(setup[y]<z+h and setup[z]<y+9)<<(d+16)
  rows.append(bits)
 n=0
 for y in range(8,160):
  for z in range(8,160):
   d=z-y;actual=bool(rows[y%8]>>(d+16)&1) if -16<=d<16 else False;expected=setup[y]<z+h and setup[z]<y+9;assert actual==expected,(y,z,h);n+=1
 maskbytes[str(h)]=b''.join(x.to_bytes(4,'little') for x in rows).hex();pairchecks[str(h)]=n
ledger={'JSR':6,'key_gate':7,'mask_unrolled':37,'save_mask_tax':5,'count_rank_row_lookup_store_restore_RTS':69}
res={'status':'OFFLINE_ADVISORY_ONLY','selection_checks':checks,'table_data_bytes':362,'reserved_with_helper':sum(n for _,_,n in plan),'placement':[{'name':n,'start':hex(a),'bytes':z} for n,a,z in plan],'helper_estimated_bytes':94,'helper_call_worst_cycles':sum(ledger.values()),'cycle_ledger':ledger,'additional_over_original12_cycles':sum(ledger.values())-12,'scratch':{'mask_then_saved_priority':'$ee','count_base_then_pointer_high':'$ed','pointer_low':'$ec'},'pair_interval_checks':pairchecks,'packed_pair_masks_hex':maskbytes,'pair_masks_bytes_each':32,'warning':'Packed bit lookup is ROM-efficient, not automatically CPU-efficient. No measured candidate speedup. Generic player/top-exit geometry not covered by the 8..159 NPC/key proof.'}
(r/'evidence/factorized-readiness.json').write_text(json.dumps(res,indent=2));print(json.dumps(res,indent=2))
