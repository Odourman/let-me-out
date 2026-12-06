import json,sys,hashlib,gzip,zipfile,collections, pathlib
root=pathlib.Path(sys.argv[1]);out=pathlib.Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
summaries=[];seen=set();active_seen=set();profiles=collections.defaultdict(collections.Counter);tot=collections.Counter();hist=collections.Counter();stages=collections.Counter();shot=collections.Counter();rooms=collections.Counter();tiers=collections.Counter();guards=collections.Counter();worst={};dupes=[]
for p in sorted(root.glob('PACH-VII-natural-*.zip')):
 with zipfile.ZipFile(p) as z:
  assert z.testzip() is None,p
  s=json.loads(z.read('summary.json'));a=hashlib.sha256();b=hashlib.sha256();count=0;act=0;previous=None;h=collections.Counter();st=collections.Counter();sh=collections.Counter();ro=collections.Counter();ti=collections.Counter();gu=collections.Counter();ww={};exits=deaths=launches=maxpoints=0
  with gzip.GzipFile(fileobj=z.open('frames.jsonl.gz')) as f:
   for line in f:
    r=json.loads(line);count+=1;assert r['index']==count and not r['bad'],(p,count)
    d,fire,reset=r['input'];v=bytes([d,int(fire),int(reset)]);a.update(v);h[r['raster']]+=1
    exp=240-[0,16,32,64,128,80,144,96,160][d];pin=r['pins'];assert pin[0]&240==exp and bool(pin[1]&128)==(not fire) and bool(pin[2]&1)==(not reset)
    pre,post=r['before'],r['post'];assert len(pre)==len(post)==120 and (previous is None or pre==previous);previous=post
    if r['active']:
     assert r['raster']==262 and not reset and r['stage_kind']!='not_gameplay' and r['shot_check']!='not_gameplay'
     assert r['gpins'][0]&240==exp and bool(r['gpins'][1]&128)==(not fire)
     act+=1;b.update(v);st[r['stage_kind']]+=1;sh[f"{r['shot_check']}_{r['steps']}"]+=1;ro[pre[58]]+=1;ti[pre[41]]+=1
     for k in ('wait','over','tail'):
      if k not in ww or r[k]<ww[k]['value']:ww[k]={'value':r[k],'row':r,'profile':s['profile'],'seed':s['seed'],'artifact':p.name}
     for g in r['guard']:gu[str(g[0])+':'+str(g[1])]+=1
     pa=pre[42]+256*pre[43];pb=post[42]+256*post[43];maxpoints=max(maxpoints,pb)
     if post[51]==1 and pre[51]==0:
      exits+=1;assert pb==min(65535,pa+45*sum(bool(x&128) for x in post[32:36]))
     else:assert pb==pa
     if post[51]==26 and pre[51]==0:deaths+=1
     if pre[4]==0 and r['shot_check']!='inactive':launches+=1
  assert count==s['frames']==26000 and act==s['active'] and a.hexdigest()==s['input_sha'] and b.hexdigest()==s['active_input_sha'] and not s['bad']
  assert h=={35:1,262:count-1},(p,h)
  assert st==s['stages'] and sh==s['shot'] and exits==s['exits'] and deaths==s['deaths'] and launches==s['launches']
  entry={k:v for k,v in s.items() if k!='worst'};entry['tier']=dict(ti);entry['archive']=p.name;entry['worst']={k:{'index':v['row']['index'],'value':v['value']} for k,v in ww.items()};summaries.append(entry)
  if a.hexdigest() in seen or b.hexdigest() in active_seen:dupes.append(p.name);continue
  seen.add(a.hexdigest());active_seen.add(b.hexdigest())
  tot.update(frames=count,active=act,exits=exits,deaths=deaths,launches=launches,sessions=1)
  profiles[s['profile']].update(frames=count,active=act,exits=exits,deaths=deaths,launches=launches,sessions=1)
  profiles[s['profile']]['maxpoints']=max(profiles[s['profile']]['maxpoints'],maxpoints)
  hist.update(h);stages.update(st);shot.update(sh);rooms.update(ro);tiers.update(ti);guards.update(gu)
  for k,v in ww.items():
   if k not in worst or v['value']<worst[k]['value']:worst[k]=v
res=dict(total=dict(tot),profiles={k:dict(v) for k,v in profiles.items()},hist=dict(hist),stages=dict(stages),shot=dict(shot),rooms=dict(rooms),tiers=dict(tiers),guards=dict(guards),duplicates=dupes,worst=worst,streams=summaries)
(out/'aggregate.json').write_text(json.dumps(res,indent=2));print(json.dumps({k:v for k,v in res.items() if k not in ('streams','worst','guards')}));print('MINIMA',json.dumps({k:{'value':v['value'],'profile':v['profile'],'seed':v['seed'],'index':v['row']['index']} for k,v in worst.items()}))
assert len(summaries)==60 and tot['active']>=1000000 and len(profiles)>=13
