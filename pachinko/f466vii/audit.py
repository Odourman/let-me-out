"""Post-run raw frame audit, canonical controller stream hashes and active classifier."""
import json,sys,hashlib,collections
from pathlib import Path
path=Path(sys.argv[1]);out=Path(sys.argv[2]);seed=int(sys.argv[3]);profile=sys.argv[4]
allhash=hashlib.sha256();activehash=hashlib.sha256();hist=collections.Counter();stages=collections.Counter();shot=collections.Counter();rooms=collections.Counter();tier=collections.Counter();guards=collections.Counter();pins=active=0;bad=[];n=0;mins={k:10**9 for k in ('wait','over','tail')};worst={};exits=deaths=launches=0;previous=None;maxpoints=0
for l in path.open():
 r=json.loads(l);n+=1;assert r['index']==n;d,f,z=r['input'];v=bytes([d,int(f),int(z)]);allhash.update(v);hist[r['raster']]+=1
 p=r['pins'];exp=240-[0,16,32,64,128,80,144,96,160][d];assert p[0]&240==exp and bool(p[1]&128)==(not f) and bool(p[2]&1)==(not z)
 pins+=1;a,b=r['before'],r['post'];assert len(a)==len(b)==120
 if previous is not None:assert a==previous
 previous=b
 if r['bad']:bad.append({'index':n,'bad':r['bad']})
 if r['active']:
  assert r['raster']==262 and not z and r['stage_kind']!='not_gameplay' and r['shot_check']!='not_gameplay'
  assert r['gpins'][0]&240==exp and bool(r['gpins'][1]&128)==(not f)
  active+=1;activehash.update(v);rooms[a[58]]+=1;tier[a[41]]+=1;stages[r['stage_kind']]+=1;shot[f"{r['shot_check']}_{r['steps']}"]+=1
  for k in mins:
   if r[k]<mins[k]:mins[k]=r[k];worst[k]=dict(index=n,value=r[k],before=a,after=b,input=r['input'],cache=r['cache'],timer=r['timer'])
  for g in r['guard']:guards[str(g[0])+':'+str(g[1])]+=1
  # The committed exit is the only normal scoring event, per protected score rules.
  pa=a[42]+256*a[43];pb=b[42]+256*b[43];maxpoints=max(maxpoints,pb)
  if b[51]==1 and a[51]==0:
   exits+=1;expected=min(65535,pa+45*sum(bool(x&128) for x in b[32:36]))
   if pb!=expected:bad.append({'index':n,'bad':'score exit','actual':pb,'expected':expected})
  elif pb!=pa:bad.append({'index':n,'bad':'score outside committed exit','actual':pb,'before':pa})
  if b[51]==26 and a[51]==0:deaths+=1
  if a[4]==0 and r['shot_check']!='inactive':launches+=1
summary=dict(seed=seed,profile=profile,frames=n,active=active,pin_qualified=pins,input_sha=allhash.hexdigest(),active_input_sha=activehash.hexdigest(),raster_hist=dict(hist),stages=dict(stages),shot=dict(shot),rooms=dict(rooms),tier=dict(tier),guard=dict(guards),mins=mins,worst=worst,exits=exits,deaths=deaths,launches=launches,maxpoints=maxpoints,bad=bad)
out.write_text(json.dumps(summary,indent=2));print('PACHVII_AUDIT '+json.dumps({k:v for k,v in summary.items() if k!='worst'}))
assert not bad,bad[:5]
