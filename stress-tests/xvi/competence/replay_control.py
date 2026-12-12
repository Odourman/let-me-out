import sys,json,zipfile,os,csv,subprocess,hashlib,time,gzip
from pathlib import Path
from collections import Counter
P=Path(__file__).parent;sys.path.insert(0,str(P/'src/rom/fullgame'))
import capture;capture.record=lambda *a,**k:None
from capture import Session
from replay import peek
from door_trial import controller
from aperture_audit import TV,native_picture
z=zipfile.ZipFile(P/'av-artifacts/XVI-native-TIA-1.zip');a=[x for l in z.read('natural.log').decode().splitlines() if l.startswith('{') and (x:=json.loads(l))['event']=='observation'];o=P/'control';o.mkdir(exist_ok=False);r=P/'runtime';os.environ['LMO_PCM_PREFIX']=str(o/'tia');last=(None,False);counts=Counter();first=[];old=None
with Session([str(r/'observer'),'HEADLESS',str(r/'HUD.bin')],'replay-control',session_limit=1000) as s,gzip.open(o/'trace.jsonl.gz','wt') as f:
 s.receive(time.monotonic()+30)
 for i,x in enumerate(a,1):
  d,fire=x['direction'],x['fire']
  if d!=last[0]:controller(s,d)
  if fire!=last[1]:s.command('STICK LEFT '+('FIRE' if fire else 'NOFIRE'))
  last=(d,fire);s.command('STEP FRAME');v=peek(s,[0x80,0x81,0x84,0xa9,0xac,0xba,0xaf,0xb3,0xb2,0xaa,0xab]);b=TV.fullmatch(s.command('TV FRAME').decode());q=dict(player=v[:2],shot=v[2],mode=v[3],lives=v[4],room=v[5],key=v[6]&127,done=v[7]);diff=[k for k in q if q[k]!=x[k]];counts['frames']+=1;counts['regular']+=int(b[3]=='262');counts['diff']+=bool(diff)
  if diff and len(first)<10:first.append([i,diff,q,{k:x[k] for k in q}])
  if old:
   for name,yes in [('exit',v[7]==1 and old[7]!=1),('pickup',(v[6]&127)==2 and (old[6]&127)==1),('unlock',v[8] and not old[8]),('death',v[7]>=3 and old[7]<3)]:
    if yes:counts[name]+=1;print(i,name,v[5],v[9]+256*v[10],flush=True);s.command(f'SCREENSHOT {o}/{name}-{i}.png')
  old=v;f.write(json.dumps(dict(frame=i,action=last,state=q,unlock=v[8],score=v[9]+256*v[10],lines=int(b[3])))+'\n')
  if i%500==0:print(i,dict(counts),flush=True)
(o/'summary.json').write_text(json.dumps(dict(counts=counts,first_diffs=first),indent=2));print(counts,first,flush=True)
