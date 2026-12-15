"""MODEL+NATIVE: inspect sampled 8x9 swept trajectories; quarantine witnesses."""
import json,sys,os
from pathlib import Path
from collections import Counter
os.environ['LMO_B_GEOMETRY']='1'
from map_bank import load_maps
from build import ROOT,HERE
maps=list(load_maps(ROOT,HERE).values());rundir=Path(sys.argv[1]);rows=[json.loads(line) for line in (rundir/'rows.jsonl').open()];counts=Counter();witness=[]
def legal(room,x,y):return 0<=x<=152 and 8<=y<=159 and all(maps[room][v//8][u//4]=='.' for v in range(y,y+9) for u in range(x,x+8))
def overlap(x,y,a,b):return abs(x-a)<8 and abs(y-b)<9
for row in rows:
 a=row.get('before');z=row['ram']
 if not a or row['raster']!=262 or a[41]>=128 or not a[44] or a[51] or z[51] or a[58]!=z[58] or a[44]!=z[44]:continue
 room=a[58]
 if room>3:continue
 for j in range(4):
  if a[32+j]<128 or z[32+j]<128:continue
  x,y=a[17+j],a[22+j];xx,yy=z[17+j],z[22+j]
  if (x,y)==(xx,yy):continue
  counts['actor_moves']+=1;problems=[]
  if x!=xx and y!=yy:problems.append('noncardinal')
  if abs(x-xx)+abs(y-yy)>4:problems.append('distance_gt_4')
  if not legal(room,x,y):counts['invalid_start']+=1;continue
  if any(not legal(room,u,v) for u in range(min(x,xx),max(x,xx)+1) for v in range(min(y,yy),max(y,yy)+1)):problems.append('swept_wall')
  if any(overlap(xx,yy,z[17+k],z[22+k]) for k in range(4) if k!=j and z[32+k]>=128):problems.append('peer_overlap_endpoint')
  for reason in problems:counts[reason]+=1
  if problems:witness.append({'frame':row['frame'],'room':room,'actor':j,'from':[x,y],'to':[xx,yy],'problems':problems})
out={'input':str(rundir),'counts':dict(counts),'witnesses':witness,'limits':'Geometry model and native observed snapshots; skip scene transitions; a witness requires manual review.'}
(rundir/'motion-analysis.json').write_text(json.dumps(out,indent=2));print(json.dumps({'input':str(rundir),'counts':counts,'witnesses':len(witness)},default=dict))
