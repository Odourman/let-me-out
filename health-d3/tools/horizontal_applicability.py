"""Offline enumeration of actual new Gopher endpoint states, not hypothetical raster proof."""
import json,glob,itertools,collections
from pathlib import Path
r=Path(__file__).resolve().parents[1];stats=collections.Counter();pairs=collections.Counter();byseed={}
setup=[]
for y in range(176):
 s=y-2
 while s>=9 and s%8 not in range(1,5):s-=1
 setup.append(s if s>=9 else 0)
for p in sorted((r/'evidence').glob('budget-*.jsonl')):
 counts=collections.Counter()
 for l in p.open():
  try:d=json.loads(l)
  except:continue
  if d.get('event')!='budget_point' or d['phase']!='WaitBlank':continue
  v=d['ram']
  if v[0x29]>=128 or not v[0x2c] or v[0x33]:continue
  counts['active_frames']+=1;alive=[i for i in range(5) if v[0x20+i]==255];found=False;same=False
  for a,b in itertools.combinations(alive,2):
   x1,x2=v[17+a],v[17+b];y1,y2=v[22+a],v[22+b];counts['live_pairs']+=1
   overlap=setup[y1]<y2+9 and setup[y2]<y1+9
   if overlap:
    counts['band_conflict_pairs']+=1
    if abs(x1-x2) in (16,32,64):counts['compatible_dx_band_pairs']+=1;found=True
   if y1==y2:
    counts['same_y_pairs']+=1
    if abs(x1-x2) in (16,32,64):counts['compatible_dx_same_y_pairs']+=1;same=True;pairs[abs(x1-x2)]+=1
  counts['any_compatible_band_frame']+=found;counts['any_compatible_same_y_frame']+=same
 stats.update(counts);byseed[p.stem]=dict(counts)
res={'totals':dict(stats),'same_y_dx_histogram':dict(pairs),'per_seed':byseed,'source':'fresh sampled stock Gopher WaitBlank RAM states, controller-only seeds','warning':'Necessary X geometry only. Not counted visible masks, eligible rendering opportunities, integrated feasibility or guaranteed natural frequency.'}
(r/'evidence/horizontal-applicability.json').write_text(json.dumps(res,indent=2));print(json.dumps(res,indent=2))
