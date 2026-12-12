#!/usr/bin/env python3
'''Read actual lossless emulated frames; diagnostic AABB visibility, not known shape/gait oracle.'''
import json,gzip,subprocess,argparse
from pathlib import Path
from collections import Counter,defaultdict,deque
import numpy as np
from PIL import Image
from vision_agent import NPC,PLAYER

def audit(p,out):
 a=list(map(json.loads,gzip.open(p/'trace.jsonl.gz','rt')));v=p/'gameplay-native.mkv';proc=subprocess.Popen(['ffmpeg','-v','error','-i',str(v),'-map','0:v:0','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE);c=Counter();r=defaultdict(Counter);streak=[0]*4;maxstreak=[0]*4;maxrun=[None]*4;prev_im=None;previous=None;pending=[];frame_bytes=160*214*3;idx=0;last=None
 while True:
  data=proc.stdout.read(frame_bytes)
  if not data:break
  assert len(data)==frame_bytes
  im=np.frombuffer(data,np.uint8).reshape(214,160,3);q=a[idx]['state'];n=a[idx+1]['state'];f=a[idx+1]['frame'];idx+=1
  # Video omitted startup; each retained image represents prior logical state, established by vision match.
  for name,k in list(pending):Image.fromarray(im).save(out/f'{name}-after.png')
  pending=[]
  if q['mode']>=128 or q['lives']==0 or q['done'] or q['room']!=n['room']:
   streak=[0]*4;prev_im=im;continue
  rr=r[q['room']];white=np.all(im==[255,255,254],axis=-1);yellow=np.all(im==[255,255,41],axis=-1);gold=np.all(im==[255,255,47],axis=-1)
  for j,(x,y,life) in enumerate(q['npcs']):
   if life!=255:streak[j]=0;continue
   y+=13;box=white[y:y+9,x:x+8];c['eligible']+=1;rr['eligible']+=1
   if box.shape!=(9,8):c['out_of_bounds']+=1;continue
   # Uncertain ownership under overlaps; don't classify as a unique visible sprite.
   overlap=any(i!=j and z[2]==255 and abs(z[0]-x)<8 and abs(z[1]-(y-13))<9 for i,z in enumerate(q['npcs']))
   if overlap:c['overlap_ambiguous']+=1;rr['overlap_ambiguous']+=1
   if not box.any():
    if yellow[y:y+9,x:x+8].any() or gold[y:y+9,x:x+8].any():c['zero_white_colored_overlap']+=1;rr['zero_white_colored_overlap']+=1;streak[j]=0;continue
    c['zero_white']+=1;rr['zero_white']+=1;streak[j]+=1
    if streak[j]>maxstreak[j]:
     maxstreak[j]=streak[j];maxrun[j]=dict(frame=f,room=q['room'],actor=j,xy=[x,y-13],length=streak[j]);name=f'longest-actor-{j}'
     if prev_im is not None:Image.fromarray(prev_im).save(out/f'{name}-before.png')
     Image.fromarray(im).save(out/f'{name}-during.png');pending.append((name,j))
   else:
    streak[j]=0
    if not overlap and any(np.array_equal(box,m.astype(bool)) for m in NPC):c['full_shape_match_any']+=1;rr['full_shape_match_any']+=1
    else:c['white_present_other']+=1;rr['white_present_other']+=1
  prev_im=im
 assert proc.wait()==0 and idx==len(a)-1,(p,idx,len(a));return dict(frames=idx,counts=c,rooms=r,longest_zero_white_streaks=maxstreak,witnesses=maxrun,limitations='Any visible pose match; exact form and gait absent from trace; overlap and intentional multiplexing not classified as bugs.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('out',type=Path);a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
 for v in sorted(a.root.glob('*v3-*/gameplay-native.mkv')):
  o=a.out/v.parent.name;o.mkdir(exist_ok=True);z=audit(v.parent,o);(o/'pixel-report.json').write_text(json.dumps(z,indent=2));print(v.parent.name,z['counts'],z['longest_zero_white_streaks'],flush=True)
