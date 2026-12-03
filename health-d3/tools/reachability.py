"""Conservative ROM instruction graph, actual assembled F6 bytes. No rewriting."""
import json,sys,collections
from pathlib import Path
sys.path.insert(0,'/tmp/health-py65')
from py65.devices.mpu6502 import MPU
r=Path(__file__).resolve().parents[1];inv=json.loads((r/'evidence/inventory-details.json').read_text());rom=(r/'evidence/build1/let-me-out.bin').read_bytes();cpu=MPU()
code=[{int(x['start'],16):x for x in b['regions'] if x['category']=='code'} for b in inv['banks']]
q=collections.deque((b,rom[b*4096+0xffc]+256*rom[b*4096+0xffd]) for b in range(4));seen=set();outside=[];ind=[];trans=[]
while q:
 bank,pc=q.popleft();pc=0xf000|(pc&4095)
 if (bank,pc) in seen:continue
 seen.add((bank,pc))
 if pc not in code[bank]:outside.append([bank,hex(pc)]);continue
 off=bank*4096+(pc&4095);op=rom[off];mn,mode=cpu.disassemble[op];n=code[bank][pc]['bytes'];nxt=pc+n;arg=rom[off+1]+256*rom[off+2] if n==3 else None
 if mode=='abs' and arg is not None and (arg&8191) in range(0x1ff6,0x1ffa):
  nb=(arg&8191)-0x1ff6;trans.append([bank,hex(pc),nb,hex(nxt)]);q.append((nb,nxt));continue
 if mn=='JMP':
  if mode=='abs':q.append((bank,arg))
  else:
   ind.append([bank,hex(pc)]);q.extend((bank,p) for p in code[bank])
 elif mn=='JSR':q.extend(((bank,arg),(bank,nxt)))
 elif mn in ('RTS','RTI','BRK'):pass
 elif mode=='rel':
  d=rom[off+1];q.extend(((bank,nxt),(bank,(nxt+(d if d<128 else d-256))&65535)))
 else:q.append((bank,nxt))
regions=[('old_plan_setup_position_low',0xf690,0xf900),('old_assist_and_plan_data',0xfd00,0xfe50),('old_refine',0xfa71,0xfa8a),('old_position_high',0xff26,0xff76)]
out=[]
for name,lo,hi in regions:
 reached=[hex(p) for b,p in seen if b==2 and lo<=p<hi];refs=[]
 for b,p in seen:
  if b!=2 or p not in code[b]:continue
  off=b*4096+(p&4095);op=rom[off];mn,mode=cpu.disassemble[op];n=code[b][p]['bytes']
  if n==3 and mode in ('abs','abx','aby','ind'):
   a=rom[off+1]+256*rom[off+2];end=a+(255 if mode in ('abx','aby') else 0)
   if a<hi and end>=lo:refs.append([hex(p),mn,mode,hex(a),hex(end)])
 out.append(dict(name=name,start=hex(lo),end_exclusive=hex(hi),bytes=hi-lo,reached_code=reached,conservative_data_references=refs))
res={'method':'Static F6 graph: all reset-bank roots; both branches; JSR caller continuation; every indirect JMP overapproximated by all compiled instruction starts in that bank. Valid noncorrupt stack only.','visited_instructions':len(seen),'unclassified_destinations':outside,'indirect_jumps':ind,'bank_transitions':trans,'regions':out}
(r/'evidence/reachability.json').write_text(json.dumps(res,indent=2));print(json.dumps({k:v for k,v in res.items() if k!='bank_transitions'},indent=2))
