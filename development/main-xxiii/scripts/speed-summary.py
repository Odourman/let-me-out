from pathlib import Path
import collections,json,gzip
D=Path('audit/integ-7d45-work')
suite=json.loads((D/'grid/summary.json').read_text())
res={}
for m in ('classic','expert'):
 a={}
 for stage in (0,2,5,8):
  rows=[r for r in suite if r['fixture'].startswith(m) and r['stage']==stage]
  actual=[s for r in rows for s in r['actual_by_actor']]
  nom=sorted({s for r in rows for s in r['first_attempt_nominal_by_actor']})
  hist=collections.Counter()
  for r in rows:
   for hs in r['actual_hist']:hist.update({int(k):v for k,v in hs.items()})
  assert not any(r['bad'] for r in rows) and len(rows)==4 and len(nom)==1 and len(actual)==16
  a[stage]=dict(first_attempt_rate=nom[0],distance=actual,mean=sum(actual)/len(actual),hist=dict(sorted(hist.items())))
 p=Path('video-classic-111' if m=='classic' else 'video-expert')
 d=json.loads((p/'native.json').read_text())
 prev=None; count=collections.Counter()
 for i,_,n,r in map(json.loads,gzip.open(p/'frames.jsonl.gz','rt')):
  q=bytes.fromhex(r)
  if prev and n==262 and q[8] and prev[8] and q[0x3a]==prev[0x3a] and not q[0x33] and not prev[0x33] and q[0x2c]==prev[0x2c] and not q[0x29]&128 and (q[0x26]-prev[0x26])%4==1:
   j=prev[0x26]
   if j<4 and q[0x20+j]==255 and prev[0x20+j]==255:
    count[abs(q[0x11+j]-prev[0x11+j])+abs(q[0x16+j]-prev[0x16+j])]+=1
  prev=q
 res[m]=dict(controlled=a,natural=dict(hist=dict(sorted(count.items())),counts=d['counts'],raster=d['raster'],active=d['active'],seed=d['seed']))
print(json.dumps(res,indent=2))
