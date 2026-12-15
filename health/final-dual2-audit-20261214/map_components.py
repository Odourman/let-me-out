"""MODEL_ONLY: 8x9 anchor connectivity, frozen maps and closed doors."""
from collections import deque
from pathlib import Path
import json,os,sys
os.environ['LMO_B_GEOMETRY']='1';base=Path('src').resolve();sys.path.insert(0,str(base/'rom/fullgame'))
from map_bank import load_maps
out={}
for name,rows in load_maps(base,base/'rom/fullgame').items():
 free={(x,y) for y in range(8,160) for x in range(4,149) if all(rows[v//8][u//4]=='.' for v in range(y,y+9) for u in range(x,x+8))}
 left=free.copy();components=[];labels={}
 while left:
  p=next(iter(left));left.remove(p);q=deque([p]);size=0;idx=len(components);labels[p]=idx
  while q:
   x,y=q.popleft();size+=1
   for n in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
    if n in left:left.remove(n);q.append(n);labels[n]=idx
  components.append(size)
 spawn=(12,82);out[name]={'legal':len(free),'components':len(components),'sizes':sorted(components,reverse=True),'spawn_legal':spawn in free,'spawn_component_size':components[labels[spawn]] if spawn in labels else None}
result={'rooms':out,'limits':'MODEL_ONLY: 8x9 grid rectangles, not ROM collision code or proof of key reachability, open door transitions or no softlock.'}
Path('map-components.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
