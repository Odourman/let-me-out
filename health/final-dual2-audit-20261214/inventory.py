"""Listing/CFG inventory; bounded model, not proof of RAM value lifetimes."""
import collections,json,runpy,sys
from pathlib import Path
from py65.devices.mpu6502 import MPU
sys.argv=['static_cfg_edges.py','independent/build-independent','analysis/stack-recomputed.json']
g=runpy.run_path('analysis/static_cfg_edges.py');ins=g['instr'];syms=g['symbols'];visited=g['visited'];edges=g['edges']
sites={(b,pc) for b,pc,_ in visited};writes={'sta','stx','sty','inc','dec','asl','lsr','rol','ror'};direct=collections.defaultdict(list);indexed=[];unknown=[]
for (b,pc),(op,data) in ins.items():
 mnemonic,mode=MPU.disassemble[data[0]]
 if mnemonic=='???' or mnemonic.lower()!=op:unknown.append([b,hex(pc),op,data.hex(),mnemonic,mode])
 if (b,pc) not in sites:continue
 if op in writes and len(data)>1:
  addr=int.from_bytes(data[1:],'little');record={'bank':b,'pc':f'{pc:04x}','op':op,'mode':mode,'operand':f'{addr:04x}'}
  if mode in ('zpx','zpy','abx','aby','inx','iny'):indexed.append(record)
  else:direct[addr].append(record)
aliases=collections.defaultdict(set)
for bank,table in syms.items():
 for name,addr in table.items():
  if 0x80<=addr<=0xff:aliases[addr].add(name)
slots=[{'address':f'{i:02x}','symbol_aliases':sorted(aliases[i]),'direct_write_sites':direct[i]} for i in range(0x80,0x100)]
calls=[]
for b,pc in sorted(g['reachable_calls']):
 target=int.from_bytes(ins[b,pc][1][1:],'little');names=sorted(name for name,v in syms[b].items() if v==target)
 calls.append({'bank':b,'site':f'{pc:04x}','target':f'{target:04x}','names':names})
# Model decimal flag over prior CFG's stack-context graph; reset starts unknown.
start=[((b,0xff80,()),d) for b in range(4) for d in (0,1)];queue=collections.deque(start);seen=set();decimal_arith=set();decimal_returns=set()
while queue:
 node,d=queue.popleft()
 if (node,d) in seen:continue
 seen.add((node,d));b,pc,stack=node
 if (b,pc) not in ins:continue
 op,_=ins[b,pc]
 if op=='cld':d=0
 if op=='sed':d=1
 if d and op in ('adc','sbc'):decimal_arith.add((b,pc))
 if d and op=='rts':decimal_returns.add((b,pc))
 for nxt in edges.get(node,()):queue.append((nxt,d))
result={'rom_sha256':g['result']['rom_sha256'],'compiled_instruction_starts':len(ins),'cfg_reachable_instruction_sites':len(sites),'cfg_states':len(visited),'reachable_jsr_sites':len(calls),'jsr_targets':calls,'unreached_jsr_sites':g['result']['unreached_jsr_sites'],'undocumented_or_mismatched_opcode_sites':unknown,'direct_riot_ram_slots':slots,'indexed_write_sites':indexed,'direct_writes_f8_ff':{f'{i:02x}':direct[i] for i in range(0xf8,0x100) if direct[i]},'decimal_model':{'visited_states':len(seen),'arithmetic_sites_in_decimal':sorted([list(x) for x in decimal_arith]),'returns_in_decimal':sorted([list(x) for x in decimal_returns])},'limitations':['CFG assumes valid queue indexes and restricts an impossible audio branch; source reachability is overapproximated otherwise.','Named symbols include constants/aliases; zero-page arrays and indexed writes are NOT assigned to every possible target.','No variable-value or full RAM alias lifetime proof, indexed ranges need separate source review.','Decimal model does not model PLP/restored flags beyond prior CFG assumptions; inspect such sites separately.']}
Path('analysis/active-inventory.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ('jsr_targets','direct_riot_ram_slots','indexed_write_sites')},indent=2));print('indexed-write sites',len(indexed))
