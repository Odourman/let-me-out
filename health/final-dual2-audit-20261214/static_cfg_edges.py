#!/usr/bin/env python3
"""Independent, value-agnostic 6507 call-stack/F6 static CFG auditor from frozen DASM listings.
Overapproximates conditional branches and legal assembled delay-table targets.
Assumes initialized RAM/queue indices and no arbitrary debugger corruption; separate dynamic tests needed.
"""
from pathlib import Path
import re, json, collections, hashlib, sys
R=Path(__file__).resolve().parents[1]
base=Path(sys.argv[1])
rom=(base/'let-me-out.bin').read_bytes()
assert len(rom)==16384
bank_names=['video','logic','map-service','room-video']
instr={}; symbols={}; illegal=[]; reviewed_bytes=0; calls=0
pattern=re.compile(r'^\s*\d+\s+([0-9a-f]{4})\s+((?:[0-9a-f]{2} ?)+)\s+([a-z]{3})\b(.*)')
for bank,name in enumerate(bank_names):
 syms={}
 for line in (base/(name+'.sym')).read_text().splitlines():
  m=re.match(r'(\S+)\s+([0-9a-f]{4})\b',line)
  if m:syms[m[1]]=int(m[2],16)
 symbols[bank]=syms
 for line in (base/(name+'.lst')).read_text().splitlines():
  m=pattern.match(line)
  if not m:continue
  pc=int(m[1],16);val=bytes.fromhex(m[2]);op=m[3].lower()
  if op in ('byte','hex','org','equ','err','end'):continue
  i=(bank,pc)
  assert i not in instr,('duplicate',i)
  expected=rom[bank*4096+(pc&0xfff):bank*4096+(pc&0xfff)+len(val)]
  assert val==expected,('different assembler bytes',i)
  instr[i]=(op,val)
  reviewed_bytes+=len(val)
  if op=='jsr':calls+=1
assert reviewed_bytes>7000,(reviewed_bytes,'suspiciously few compiled bytes')
# Stack is explicit tuple of return PCs, plus -1 markers for PHA.
# Traverse all branch paths for each bank reset gateway, preserving F6 mapping.
frontier=collections.deque((bank,0xff80,()) for bank in range(4))
edges=collections.defaultdict(set);visited=set();errors=[];maxdepth=0;worst=[];reachable_calls=set();indirects=set();bank_edges=collections.Counter();max_states=200_000
while frontier:
 bank,pc,frames=frontier.popleft();state=(bank,pc,frames)
 if state in visited:continue
 visited.add(state)
 if len(visited)>max_states:raise RuntimeError('CFG explosion; do not claim PASS')
 depth=sum(1 if f==-1 else 2 for f in frames)
 if depth>maxdepth:maxdepth=depth;worst=[(bank,hex(pc),frames)]
 elif depth==maxdepth and len(worst)<5:worst.append((bank,hex(pc),frames))
 if depth>8:errors.append(('stack_overflow',bank,hex(pc),depth));continue
 if (bank,pc) not in instr:errors.append(('not_instruction',bank,hex(pc),frames));continue
 op,data=instr[(bank,pc)];next_pc=pc+len(data);nb=bank
 if len(data)==3:
  address=int.from_bytes(data[1:],'little')
  if 0xfff6<=address<=0xfff9:nb=address-0xfff6
 if nb!=bank:bank_edges[(bank,nb)]+=1
 def enqueue(t=next_pc,fs=frames,b=nb):
  edges[state].add((b,t,fs));frontier.append((b,t,fs))
 if op=='jsr':
  target=int.from_bytes(data[1:],'little');reachable_calls.add((bank,pc));enqueue(target,frames+(next_pc,))
 elif op=='rts':
  if not frames or frames[-1]==-1:errors.append(('unpaired_rts',bank,hex(pc),frames))
  else:enqueue(frames[-1],frames[:-1])
 elif op in ('pha','php'):enqueue(next_pc,frames+(-1,))
 elif op in ('pla','plp'):
  if not frames or frames[-1]!=-1:errors.append(('unpaired_pla',bank,hex(pc),frames))
  else:enqueue(next_pc,frames[:-1])
 elif op=='txs':
  if pc!=0xf004 or bank not in (0,3):errors.append(('unexpected_txs',bank,hex(pc)))
  enqueue(next_pc,())
 elif op=='jmp':
  if data[0]==0x6c:
   indirects.add((bank,pc))
   targets={addr for name,addr in symbols[bank].items() if re.fullmatch(r'Delay\d+(?:_\d+)?',name)}
   if not targets:errors.append(('unresolved_indirect',bank,hex(pc)))
   for target in targets:enqueue(target)
  else:enqueue(int.from_bytes(data[1:],'little'))
 elif op in ('bcc','bcs','beq','bne','bmi','bpl','bvc','bvs'):
  enqueue()
  # Value proof only for nested projectile-kill caller: bank2 F323 LDA #1,
  # F325 JSR FA6E -> JMP FA90 -> STA FFF7 -> bank1 FA93 JMP FA9A -> CMP #FF.
  # None of bridge instructions changes A. Therefore BEQ at FA9C cannot take MusicTick.
  impossible=(bank==1 and pc==0xfa9c and bool(frames) and frames[-1]==0xf328)
  if impossible:
   assert instr[2,0xf323][1]==bytes.fromhex('a901') and instr[2,0xf325][1]==bytes.fromhex('206efa')
   assert instr[2,0xfa6e][1]==bytes.fromhex('4c90fa') and instr[2,0xfa90][1]==bytes.fromhex('8df7ff')
   assert instr[1,0xfa93][1]==bytes.fromhex('4c9afa') and instr[1,0xfa9a][1]==bytes.fromhex('c9ff')
  else:enqueue(next_pc+int.from_bytes(data[1:],'little',signed=True))
 elif op in ('brk','rti'):errors.append(('interrupt_branch',bank,hex(pc)))
 else:enqueue()
result={'rom_sha256':hashlib.sha256(rom).hexdigest(),'byte_matches':reviewed_bytes,'distinct_instruction_starts':len(instr),
 'reachable_cfg_states':len(visited),'jsr_sites_compiled':calls,'jsr_sites_reached':len(reachable_calls),
 'indirect_jump_sites':sorted([list(x) for x in indirects]),'bank_edges':{str(k):v for k,v in bank_edges.items()},
 'conservative_stack_max_bytes':maxdepth,'minimum_allowed_sp':hex(255-maxdepth), 'max_examples':worst,
 'errors':errors,'limitations':['CFG assumes all assembled DelayN targets as possible; source-authorized valid queue/index range',
 'not a memory-corruption proof','not a proof of 76-cycle per visible scanline','does not model every scalar RAM live range']}
result["unreached_jsr_sites"]=[(b,hex(p),hex(int.from_bytes(v[1:],"little"))) for (b,p),(o,v) in instr.items() if o=="jsr" and (b,p) not in reachable_calls]
result["all_max_depth_contexts"]=[{"bank":b,"pc":hex(pc),"returns":[hex(x) if x!=-1 else "PUSH" for x in f]} for b,pc,f in sorted(visited) if sum(1 if x==-1 else 2 for x in f)==maxdepth]
result["all_max_depth_calls"]=[{"bank":b,"pc":hex(pc),"returns":[hex(x) for x in f]} for b,pc,f in sorted(visited) if (b,pc) in instr and instr[b,pc][0]=="jsr" and sum(1 if x==-1 else 2 for x in f)==maxdepth-2]
result["menu_access_contexts"]=[{"bank":b,"pc":hex(pc),"returns":[hex(x) for x in f]} for b,pc,f in sorted(visited) if b==1 and pc in (0xf82d,0xf85f,0xf891,0xf8c3,0xf8f5,0xfa6b)]
Path(sys.argv[2]).write_text(json.dumps(result,indent=2));print(json.dumps({k:v for k,v in result.items() if k not in ('max_examples','limitations','all_max_depth_contexts','all_max_depth_calls','menu_access_contexts')},indent=2))
assert not errors and maxdepth<=8 and len(visited)>5000
