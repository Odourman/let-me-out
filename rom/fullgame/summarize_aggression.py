import json,sys,collections,statistics,hashlib,pathlib
root=pathlib.Path('/tmp/lmo-compare')
labels=['p9','run24','run30','run36','run48','secondp9','second24','second30','second36','second48']
res={}
for label in labels:
 path=root/(label+'.log');data=[json.loads(l) for l in path.open() if l.startswith('{')];obs=[r for r in data if r['event']=='observation'];events=[];last=None;forbid=[];commands=collections.Counter();speed={phase:[[0,0,0,0] for _ in range(5)] for phase in ('patrol','hunt')};stage={};current={};shots=0;life_loss=0
 for r in data:
  if r['event']!='tx':continue
  c=bytes.fromhex(r['hex']).decode().rstrip('\x04');commands[c.split()[0]]+=1
  if c.startswith('PEEK') and any(int(x,16) in (0xae,0xad,0xe4) for x in c.split()[1:]):forbid.append(c)
  if c.startswith('POKE'):forbid.append(c)
 for o in obs:
  active=o['mode']<128 and o['lives']>0 and o['done']==0 and o['scanlines']==262
  if last:
   life_loss+=max(0,last['lives']-o['lives'])
   same=last['room']==o['room'] and last['mode']==o['mode'] and last['lives']==o['lives'] and last['done']==0 and active and last['mode']<128 and last['lives']>0
   if same:
    if o['hunt'] and not last['hunt']:
     current={'room':o['room'],'level':o['mode'],'first_shot':o['frame'],'kills':0,'shots':0};events.append(current)
    if o['shot'] and not last['shot']:
     shots+=1
     if current:current['shots']+=1
    kills=sum(a[2]==255 and b[2]!=255 for a,b in zip(last['npcs'],o['npcs']))
    if current and kills:
     current['kills']+=kills;current.setdefault('first_kill',o['frame'])
    if current and o['key']==1 and last['key']==0:
     current.update(drop=o['frame'],kills_at_drop=current['kills'])
    if current and o['key']==2 and last['key']==1:current['pickup']=o['frame']
    for i,(a,b) in enumerate(zip(last['npcs'],o['npcs'])):
     if a[2]!=255 or b[2]!=255:continue
     d=abs(a[0]-b[0])+abs(a[1]-b[1]);phase='hunt' if o['hunt'] else 'patrol';v=speed[phase][i];v[0]+=d;v[1]+=1;v[2]+=int(d>0);v[3]=max(v[3],d)
   elif o['done']==1 and last['done']==0 and current:current['exit']=o['frame']
   elif o['lives']<last['lives'] and current:current['death']=o['frame'];current={}
   elif not same and (o['room']!=last['room'] or o['mode']!=last['mode']):current={}
  last=o
 summary=next((x for x in reversed(data) if x['event']=='finish'),None)
 ident=next(x for x in data if x['event']=='identity');res[label]={'identity':ident,'finish':summary,'shots':shots,'life_loss':life_loss,'rooms':events,'forbidden':forbid,'speed':{phase:{'per_actor':[round(s[0]*59.94/s[1],2) if s[1] else None for s in vals],'distance':sum(s[0] for s in vals),'actor_frames':sum(s[1] for s in vals),'actual_px_sec':round(sum(s[0] for s in vals)*59.94/max(1,sum(s[1] for s in vals)),2),'max_steps':[s[3] for s in vals]} for phase,vals in speed.items()},'log_sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
(root/'comparison-summary.json').write_text(json.dumps(res,indent=2))
for k,v in res.items():print(k, {x:v['finish'][x] for x in ('frames','exits','deaths','score','lives','scanlines')},'shots',v['shots'],'kills at drops',[r.get('kills_at_drop') for r in v['rooms'] if 'drop' in r], 'speed',[(x,s['actual_px_sec'],s['per_actor'],s['max_steps']) for x,s in v['speed'].items()], 'forbidden',len(v['forbidden']))
