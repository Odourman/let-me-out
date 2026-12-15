"""Conservative finite geometry for frozen maps; MODEL_ONLY, not emulator proof."""
import json,os,sys,hashlib
from collections import deque
from pathlib import Path
os.environ['LMO_B_GEOMETRY']='1';base=Path('../audit/src').resolve();sys.path.insert(0,str(base/'rom/fullgame'))
from map_bank import load_maps
maps=load_maps(base,base/'rom/fullgame');out={};fixtures=[]
for ri,(name,grid) in enumerate(maps.items()):
 def clear(x,y):return all(grid[v//8][u//4]=='.' for u in range(x,x+8) for v in range(y,y+9))
 player={(x,y) for x in range(4,149) for y in range(8,160) if clear(x,y)}
 assert (12,82) in player
 q=deque([(12,82)]);reach={(12,82)}
 while q:
  x,y=q.popleft()
  for z in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
   if z in player and z not in reach:reach.add(z);q.append(z)
 npc={(x,y) for x in range(0,153) for y in range(8,160) if clear(x,y)}
 inaccessible=[];extreme={};eligible=0
 for kx,ky in npc:
  w=next(((px,py) for py in range(max(8,ky-8),min(159,ky+8)+1) for px in range(max(4,kx-7),min(148,kx+7)+1) if (px,py) in reach and ((px+7-kx)&255)<15 and ((py+8-ky)&255)<17),None)
  if w is None:inaccessible.append((kx,ky))
  else:
   eligible+=1
   for label,key in [('left',-kx),('right',kx),('top',-ky),('bottom',ky)]:
    if label not in extreme or key>extreme[label][0]:extreme[label]=(key,(kx,ky),w)
 exit_y=159 if ri&1 else 8
 door=[(x,exit_y) for x in range(64,89) if (x,exit_y) in reach]
 assert not inaccessible and door,(name,len(inaccessible),door)
 out[name]={'reachable_player_anchors':len(reach),'free_player_anchors':len(player),'conservative_legal_key_anchors':len(npc),'pickup_reachable':eligible,'pickup_unreachable':len(inaccessible),'door_approaches_at_boundary':len(door),'extreme_key_positions':{k:{'key':v[1],'player_witness':v[2]} for k,v in extreme.items()}}
 for label,(_,kp,pp) in extreme.items():fixtures.append({'room':ri,'extreme':label,'key':kp,'player':pp,'door_example':door[0]})
result={'rooms':out,'limits':'MODEL_ONLY: 8x9 rectangles, frozen closed-door map, one-pixel cardinal connectivity, candidate key anchors are superset not proven reachable carrier death, ignores enemies/movement implementation; no ROM execution, no proof exit sequence completes.'}
Path('key-geometry.json').write_text(json.dumps(result,indent=2)+'\n');Path('key-extremes.json').write_text(json.dumps(fixtures,indent=2)+'\n');print(json.dumps(result,indent=2))
