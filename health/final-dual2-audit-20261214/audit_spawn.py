"""Read-only room spawn and form invariants over qualified observer traces."""
import json,sys,collections,hashlib
from pathlib import Path
out={}
for path in map(Path,sys.argv[1:]):
 c=collections.Counter();shapes=collections.Counter();carriers=collections.Counter();joint=collections.Counter();errors=[];samples=[]
 for line in path.open():
  r=json.loads(line);a=r['before'];z=r['post'];reset=bool(r['input'][2]);i=r['index']
  if r['raster']!=262 or reset:continue
  active=lambda q:q[41]<128 and q[44]>0 and q[51]==0 and q[58]<4
  if active(a) and active(z) and a[58]==z[58] and a[44]==z[44]:
   c['same_scene_frames']+=1
   if a[46]!=z[46]:
    c['carrier_changes']+=1
    if len(errors)<12:errors.append({'frame':i,'reason':'carrier change','before':a,'after':z})
   for j in range(4):
    if a[32+j]>=128 and z[32+j]>=128:
     c['live_actor_comparisons']+=1
     if ((a[27+j]>>2)&3)!=((z[27+j]>>2)&3):
      c['live_shape_changes']+=1
      if len(errors)<12:errors.append({'frame':i,'reason':'live shape change','actor':j,'before':a,'after':z})
  # Room start after room commit, death animation, menu start or restart.
  transition=active(z) and (a[51]!=0 or a[41]>=128 or a[44]==0 or a[44]!=z[44]) and all(v>=128 for v in z[32:36])
  if transition:
   carrier=z[46]; forms=[(z[27+j]>>2)&3 for j in range(4)];c['room_starts']+=1;carriers[str(carrier)]+=1
   for form in forms:shapes[str(form)]+=1
   if carrier<4:joint[f'{carrier}:{forms[carrier]}']+=1
   else:
    c['invalid_carrier']+=1
    if len(errors)<12:errors.append({'frame':i,'reason':'carrier outside 0..3','after':z})
   if len(set(forms))<4:c['room_with_duplicate_forms']+=1
   samples.append({'frame':i,'room':z[58],'carrier':carrier,'forms':forms,'xy':list(zip(z[17:21],z[22:26]))})
 result={'input':str(path),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'counts':dict(c),'shape_counts':dict(shapes),'carrier_counts':dict(carriers),'carrier_form_joint':dict(joint),'samples':samples,'witnesses':errors,'limits':'Observed biased gameplay trajectories; filtered room-start transitions; not an iid experiment or proof of PRNG uniformity.'}
 out[path.parent.name]=result;print(path.parent.name,dict(c),'shapes',dict(shapes),'carrier',dict(carriers),'witnesses',len(errors),flush=True)
Path('analysis/spawn-audit.json').write_text(json.dumps(out,indent=2)+'\n')
