import re,json,pathlib,collections
import argparse
p=argparse.ArgumentParser();p.add_argument('build_directory',type=pathlib.Path);p.add_argument('output',type=pathlib.Path);a=p.parse_args();base=a.build_directory
rom=(base/'let-me-out.bin').read_bytes()
names=['video','logic','map-service','room-video']; ins={}; syms={}; calls=[]
for bank,name in enumerate(names):
 syms[bank]={m[1]:int(m[2],16) for l in (base/(name+'.sym')).read_text().splitlines() if (m:=re.match(r'(\S+)\s+([0-9a-f]{4})\b',l))}
 for l in (base/(name+'.lst')).read_text().splitlines():
  m=re.match(r'^\s*\d+\s+([0-9a-f]{4})\s+((?:[0-9a-f]{2} ?)+)\s+([a-z]{3})\b(.*)',l)
  if not m:continue
  pc=int(m[1],16); data=bytes.fromhex(m[2]);op=m[3];arg=m[4].strip().split(';')[0].strip()
  if op in ['byte','hex','org','equ','err','end']:continue
  ins[bank,pc]=(data,op,arg)
  if op=='jsr':calls.append(dict(bank=bank,pc=hex(pc),target=arg))
for (b,pc),(bs,op,arg) in ins.items():
 assert bs==rom[b*4096+(pc&4095):b*4096+(pc&4095)+len(bs)],(b,pc)
assert sum(len(v[0]) for v in ins.values())==7360
start=[(b,0xff80,()) for b in range(4)]; todo=collections.deque(start);seen=set();errors=set();maxdepth=0;worst=[];indirect=set(); reachedcalls=set();edges=set()
while todo:
 b,pc,stack=todo.popleft();key=b,pc,stack
 if key in seen:continue
 seen.add(key)
 if len(seen)>1000000:raise Exception('state limit')
 depth=sum(1 if x is None else 2 for x in stack)
 if depth>maxdepth:maxdepth=depth;worst=[(b,hex(pc),stack)]
 elif depth==maxdepth and len(worst)<20:worst.append((b,hex(pc),stack))
 if depth>12:errors.add(('excess',b,hex(pc)));continue
 if (b,pc) not in ins:errors.add(('not_instruction',b,hex(pc),stack));continue
 data,op,arg=ins[b,pc];nxt=pc+len(data); nb=b
 if len(data)==3 and 0xfff6<=int.from_bytes(data[1:],'little')<=0xfff9:nb=int.from_bytes(data[1:],'little')-0xfff6
 def add(p,st=stack,bank=nb):todo.append((bank,p,st))
 if op=='jsr':
  target=int.from_bytes(data[1:],'little');reachedcalls.add((b,pc));edges.add((b,pc,nb,target,depth));add(target,stack+(nxt,))
 elif op=='rts':
  if not stack or stack[-1] is None:errors.add(('bad_rts',b,hex(pc),stack))
  else:add(stack[-1],stack[:-1])
 elif op in ['pha','php']:add(nxt,stack+(None,))
 elif op in ['pla','plp']:
  if not stack or stack[-1] is not None:errors.add(('bad_pop',b,hex(pc),stack))
  else:add(nxt,stack[:-1])
 elif op=='txs':
  assert pc==0xf004 and b in (0,3)
  add(nxt,())
 elif op=='jmp':
  if data[0]==0x6c:
   indirect.add((b,pc,arg))
   # Overapproximate every assembled Delay entry. All legal table targets are included.
   for label,target in syms[b].items():
    if re.fullmatch(r'Delay\d+(?:_\d+)?',label):add(target)
  else:add(int.from_bytes(data[1:],'little'))
 elif op in ['bcc','bcs','beq','bne','bmi','bpl','bvc','bvs']:
  add(nxt);add(nxt+int.from_bytes(data[1:],'little',signed=True))
 elif op in ['rti','brk']:errors.add((op,b,hex(pc)))
 else:add(nxt)
result=dict(states=len(seen),max_bytes=maxdepth,min_sp=255-maxdepth,worst=worst,errors=sorted(errors,key=str),indirect=sorted(indirect),calls=calls,reached_calls=sorted(reachedcalls),unreached_calls=[x for x in calls if (x['bank'],int(x['pc'],16)) not in reachedcalls],call_edges=sorted(edges))
a.output.write_text(json.dumps(result,indent=2));print(json.dumps(dict(states=len(seen),max_bytes=maxdepth,min_sp=255-maxdepth,errors=len(errors),call_sites=len(calls),reached_call_sites=len(reachedcalls))))
