"""Offline advisory tables only. Does not assemble, patch, or run a candidate ROM."""
import json,hashlib
from pathlib import Path
root=Path(__file__).resolve().parents[1];inv=json.loads((root/'evidence/rom-inventory.json').read_text());gaps=[(int(g['start'],16),int(g['end'],16)+1) for g in inv['banks'][1]['gaps']]
def fits(a,n):return any(lo<=a and a+n<=hi for lo,hi in gaps)
schedule3=[]
for i in range(18):
 schedule3.append(i%3)
 if i==5:schedule3.append(0)
 if i==11:schedule3.append(1)
assert len(schedule3)==20

def pick(mask,clock,improved=False):
 live=[i for i in range(5) if mask>>i&1]
 if not live:return clock%5
 rank=clock//3%len(live)
 if improved and len(live)==3:rank=schedule3[clock//3]
 return live[rank]
alltables={};checks=0
for improved in (False,True):
 table=bytes(pick(mask,phase*3,improved) if mask else 0 for phase in range(20) for mask in range(32));alltables[str(improved)]=table.hex()
 for clock in range(60):
  for mask in range(32):
   actual=table[(clock//3)*32+mask] if mask else clock%5
   assert actual==pick(mask,clock,improved);checks+=1
# Full masks still modelled although a genuine floor-key room has <=4 living NPCs.
proof=[]
for improved in (False,True):
 for count in range(1,6):
  mask=(1<<count)-1;gaps_by=[]
  for actor in range(count):
   occasions=[clock for clock in range(60) if clock%3==2 and pick(mask,clock,improved)==actor]
   gaps_by.append(max((occasions[(i+1)%len(occasions)]+(60 if i==len(occasions)-1 else 0)-v-1) for i,v in enumerate(occasions)))
  proof.append(dict(improved=improved,living=count,maximum_periodic_absence=gaps_by,domain='same-Y, key lit 2/3, ideal reserved actor visible on every dark-key frame; model only'))
placement=[('rows0to7',0xf500,256),('rows8to19',0xfd00,384),('RowLow61',0xf100,61),('RowHigh61',0xf140,61),('Default61',0xf180,61),('helper_capacity',0xf200,91),('bank1_return_bridge',0xf6aa,3)]
for _,a,n in placement:assert fits(a,n),(hex(a),n)
# Values60 alias phase0, because HUD increments before the next video clamps60->0.
rowaddr=[0xf500+p*32 if p<8 else 0xfd00+(p-8)*32 for p in range(20)]
low=[rowaddr[(f%60)//3]&255 for f in range(61)];high=[rowaddr[(f%60)//3]>>8 for f in range(61)]
assert all((lo+31)<=255 for lo in low)
ledger={'key_floor_gate':7,'switch_and_dispatch':7,'live_mask_BIT_TAY_max':39,'zero_mask_branch_not_taken':2,'row_pointer_lookup':22,'cache_store':3,'return_bridge':10}
result={'status':'OFFLINE_MODEL_NOT_IMPLEMENTED','checks':checks,'table_bytes_each':640,'E3_table_sha256':hashlib.sha256(bytes.fromhex(alltables['False'])).hexdigest(),'improved_table_sha256':hashlib.sha256(bytes.fromhex(alltables['True'])).hexdigest(),'rank_schedule_three':schedule3,'model_absence':proof,'placement':[dict(name=n,address=f'{a:04x}',bytes=z) for n,a,z in placement],'reserved_bank1_bytes':sum(n for _,_,n in placement),'runtime_cycle_ledger_key_floor':ledger,'cycles_sum':sum(ledger.values()),'no_floor_key_gate_cycles':8,'lookup_row_low_61':low,'lookup_row_high_61':high,'tables_hex':alltables,'RAM':{'cross_phase_cache':'$f5 overwritten by PlanOrigin only after consumption','pointer':'$ec/$ed after logic and after preceding raster; planner resets before subsequent reads','saved_for_refine':'$ee before SortNext initialises PlanMin','new_allocated_bytes':0,'new_lifetime_bytes':1},'warning':'Not a proven safe budget. Frozen D2 has a reproduced legal-box injected VBLANK underflow. Complete baseline repair and new independent phase timing first.'}
(root/'evidence/table-feasibility.json').write_text(json.dumps(result,indent=2));print(json.dumps({k:v for k,v in result.items() if k not in ('tables_hex','lookup_row_low_61','lookup_row_high_61')},indent=2))
