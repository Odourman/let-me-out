from pathlib import Path
from collections import Counter
import json,hashlib,sys
r=Path(sys.argv[1]);b=(r/'map-service.bank').read_bytes()
assert hashlib.sha256((r/'let-me-out.bin').read_bytes()).hexdigest()=='df1ff4137367feed9d83ac02d6e424190db39fd19790b7b66f7190407c2454e2'
def cells(x,y):
 return {(cx,cy) for cx in range(x//4,(x+7)//4+1) for cy in range(y//8,(y+8)//8+1)}
def wall(m,c):
 x,y=c;return bool(b[0x900+m*256+y*5+x//8] & (1<<(x%8)))
counts=Counter();examples=[]
for m in range(4):
 for y in range(168):
  for x in range(153):
   old=cells(x,y)
   if any(wall(m,c) for c in old):continue
   counts['legal_start']+=1
   for dx,dy in [(d,0) for d in (-2,-1,1,2)]+[(0,d) for d in (-2,-1,1,2)]:
    xx,yy=x+dx,y+dy
    if not(0<=xx<=152 and 0<=yy<=167):continue
    new=cells(xx,yy);diff=new-old
    assert any(wall(m,c) for c in new)==any(wall(m,c) for c in diff)
    counts['legal_start_inbounds_moves']+=1;counts['new_cells_'+str(len(diff))]+=1
    if not diff:counts['same_or_subset']+=1
for wid,kind,old,new in [('005','npc first',(56,121),(56,119)),('005','npc retry',(56,121),(54,121)),('006','player X',(58,79),(57,79)),('006','player Y',(57,79),(57,80)),('006','npc first',(59,121),(59,119)),('006','npc retry',(59,121),(57,121))]:
 o,n=cells(*old),cells(*new); examples.append(dict(witness=wid,kind=kind,old=old,new=new,old_open=not any(wall(3,c) for c in o),new_open=not any(wall(3,c) for c in n),all_cells=len(n),new_cells=sorted(n-o)))
for x in range(256):
 for y in range(256):
  for live in (False,True):assert ((x<8) and live and (y<9)) == ((y<9) and (x<8) and live)
print(json.dumps(dict(kind='SOURCE_DERIVED_GEOMETRIC_MODEL_NOT_EMULATOR',counts=counts,examples=examples,target_predicate_tests=256*256*2),indent=2))
