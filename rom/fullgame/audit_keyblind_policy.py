"""Audit actual read-only policy logs and evaluate its real target-selection AST.
No replay, no hidden-state observations used for decisions. Counterfactual
changes an external carrier field, not the ROM or public policy input.
"""
import argparse,ast,hashlib,json,re
from pathlib import Path
from capture import record
from prove_progression import aim_for
from map_bank import load_maps
from build import ROOT,HERE
p=argparse.ArgumentParser();p.add_argument('logs',nargs='+',type=Path);a=p.parse_args();source=(HERE/'play_keyblind.py').read_text();tree=ast.parse(source);expr=next(n.value for n in ast.walk(tree) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='ordered' for t in n.targets));program=compile(ast.Expression(expr),'<actual-target-expression>','eval');env={'sorted':sorted,'max':max,'abs':abs,'__builtins__':{}};maps=list(load_maps(ROOT,HERE).values());public={'pos':(50,80),'npcs':[(60,80,255),(40,80,255),(90,100,255),(50,100,0),(50,70,255)]};chosen=[]
for carrier in range(5):
 external_state=dict(public,carrier=carrier);policy_input={k:external_state[k] for k in ('pos','npcs')};chosen.append(eval(program,dict(env,**policy_input))[0])
assert len(set(chosen))==1 and chosen[0]==(40,80,255)
record('counterfactual',source_sha256=hashlib.sha256(source.encode()).hexdigest(),cases=5,chosen=chosen[0],hidden_field_not_exposed=True)
allow={0x80,0x81,0x83,0x84,0x88,0xa9,0xaa,0xab,0xac,0xaf,0xb0,0xb1,0xb3,0xba,*range(0x91,0x9b),*range(0xa0,0xa5)}
for path in a.logs:
 pending=[];key=None;reads=0;observations={};decisions=0;fires=0;fallback=0;nearest_fire=0;episodes=[];current=None;prior=None;bad=[];fin=None;identity=None
 for l in path.open():
  if not l.startswith('{'):continue
  r=json.loads(l);ev=r['event']
  if ev=='identity':identity=r
  elif ev=='finish':fin=r
  elif ev=='tx':
   c=bytes.fromhex(r['hex']).decode().rstrip('\x04');assert not c.startswith('POKE'),c
   pending=[int(v,16) for v in c.split()[1:]] if c.startswith('PEEK ') else []
   if pending:
    assert set(pending)<=allow,(path,pending);reads+=len(pending)
    if {0xb0,0xb1}&set(pending):assert key==1,(path,key,pending)
  elif ev=='ack' and pending:
   vals=[int(v,16) for v in re.findall(r' = 0x([0-9a-f]+)',r['answer'])];assert len(vals)==len(pending),(path,pending,vals)
   if 0xaf in pending:key=vals[pending.index(0xaf)]&127
   pending=[]
  elif ev=='observation':
   observations[r['frame']]=r;active=r['mode']<128 and r['lives']>0 and not r['done'];same=prior and prior['room']==r['room'] and prior['mode']==r['mode'] and prior['lives']==r['lives'] and prior['done']==0
   if same and r['hunt'] and not prior['hunt'] and active:
    current={'room':r['room'],'first_shot':r['frame'],'kills':0,'rising_shot':0};episodes.append(current)
   if current and same:
    if r['shot'] and not prior['shot']:current['rising_shot']+=1
    kills=sum(x[2]==255 and y[2]!=255 for x,y in zip(prior['npcs'],r['npcs']))
    if kills:current['kills']+=kills;current.setdefault('first_kill',r['frame'])
    if prior['key']==0 and r['key'] in (1,2):current.update(drop=r['frame'],kills_at_drop=current['kills'],same_frame_pickup=r['key']==2)
    if prior['key']!=2 and r['key']==2:current['pickup']=r['frame']
    if r['done']==1:current['exit']=r['frame'];current=None
   elif current and prior and r['lives']<prior['lives']:current['death']=r['frame'];current=None
   elif current and not same:current=None
   prior=r
  elif ev in ('decision','fire_decision'):
   o=observations[r['frame']];pos=tuple(o['player']);npcs=[tuple(q) for q in o['npcs']];ordered=eval(program,dict(env,pos=pos,npcs=npcs));target=ordered[0] if ordered and o['key']==0 else None
   if ev=='decision':
    assert r['target']==(list(target) if target else None),(path,r,target);decisions+=1
   elif target:
    fires+=1;aim=aim_for(maps[o['room']],pos,target)
    if aim==r['aim']:nearest_fire+=1
    else:
     assert aim is None and r['aim'] in [aim_for(maps[o['room']],pos,q) for q in ordered],(path,r,aim);fallback+=1
 assert fin and identity
 record('policy_audit',file=path.name,log_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),identity=identity,allowed_reads=reads,forbidden_reads=0,writes=0,nearest_decisions=decisions,pre_drop_fire=fires,nearest_fire=nearest_fire,fallback_fire=fallback,episodes=episodes,finish=fin)
