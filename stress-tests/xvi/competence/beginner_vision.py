#!/usr/bin/env python3
import random,argparse,csv,gzip,hashlib,json,os,subprocess,sys,time
from pathlib import Path
from collections import Counter
from PIL import Image
import numpy as np
from vision_agent import Agent,pixels,d,P
from replay import peek
from door_trial import controller
from aperture_audit import TV
import capture
capture.record=lambda *a,**k:None
from capture import Session
p=argparse.ArgumentParser();p.add_argument('--style',required=True);p.add_argument('--seed',type=int,required=True);p.add_argument('--frames',type=int,default=3000);p.add_argument('--variant',default='HUD');p.add_argument('--out',type=Path,required=True);a=p.parse_args();o=a.out.resolve();o.mkdir(parents=True,exist_ok=False);r=P/'runtime';rom=r/(a.variant+'.bin');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();expected={'B':'afbcb864e7a0dcb017cc60d9c3fbb008687666d60134a9d7d0c76e82b3469149','HUD':'e22b375c3a0b8d3776c94f080436dc1a918cefdf077988df405fd47a5fea5390','DEATH':'204861e660d8c771157135e229ea395ffe89da7c1ef2aa23f397a5cbf9691248'};assert sha(rom)==expected[a.variant];os.environ['LMO_PCM_PREFIX']=str(o/'tia');agent=Agent(a.style,a.seed);rng=random.Random(a.seed);beginner_action=(None,False)
(o/'identity.json').write_text(json.dumps(dict(style=a.style,seed=a.seed,variant=a.variant,frames=a.frames,rom_sha=sha(rom),emulator_sha=sha(r/'observer'),decision_source='RGB-only novice baseline: 27-frame reaction and seeded mistakes'),indent=2));last=(None,False);old=None;obs=None;img=None;counts=Counter();rooms={i:Counter() for i in range(4)};maxscore=0;pending=[];saved=0
v=subprocess.Popen(['ffmpeg','-v','error','-y','-threads','1','-f','rawvideo','-pix_fmt','rgb24','-s','160x214','-r','31469/524','-i','-','-c:v','ffv1','-threads','1','-pix_fmt','bgr0',str(o/'raw-video.mkv')],stdin=subprocess.PIPE)
try:
 with Session([str(r/'observer'),'HEADLESS',str(rom)],'vision-v2',session_limit=1800) as s,gzip.open(o/'trace.jsonl.gz','wt') as log:
  s.receive(time.monotonic()+30);(o/'emulator.txt').write_bytes(s.command('VERSION REVISION')+s.command('CARTRIDGE MAPPER'))
  for f in range(1,a.frames+1):
   if f-1<=a.seed or obs is None or obs['room'] is None:beginner_action=agent.act(obs,f-1)
   elif (f-1-a.seed)%27==0:
    if rng.random()<.35:beginner_action=(None,rng.random()<.15)
    elif rng.random()<.6:beginner_action=(rng.choice(('LEFT','RIGHT','UP','DOWN')),rng.random()<.25)
    else:beginner_action=agent.act(obs,f-1)
   elif (f-1-a.seed)%27==1:beginner_action=(beginner_action[0],False)
   direction,fire=beginner_action
   if direction!=last[0]:controller(s,direction)
   if fire!=last[1]:s.command('STICK LEFT '+('FIRE' if fire else 'NOFIRE'))
   last=direction,fire;s.command('STEP FRAME');b=TV.fullmatch(s.command('TV FRAME').decode());assert b;top,bottom,lines=map(int,b.groups());z=peek(s,[0x80,0x81,0x84,0x85,0x86,0xa9,0xac,0xaa,0xab,0xba,0xaf,0xb3,0xb2,*range(0x91,0x95),*range(0x96,0x9a),*range(0xa0,0xa4),0x280,0x0c]);k=peek(s,[0xb0,0xb1]) if z[10]&127==1 else None
   q=dict(player=z[:2],shot=z[2],projectile=z[3:5],mode=z[5],lives=z[6],score=z[7]+256*z[8],room=z[9],key=z[10]&127,done=z[11],unlock=z[12],npcs=list(zip(z[13:17],z[17:21],z[21:25])),pins=z[25:27],keypos=k);pin=255-{'LEFT':64,'RIGHT':128,'UP':16,'DOWN':32,None:0}[direction];assert q['pins'][0]==pin and bool(q['pins'][1]&128)==(not fire),(f,q,last)
   prev=img;tmp=o/'current.png';s.command('SCREENSHOT '+str(tmp));arr=np.asarray(Image.open(tmp).convert('RGB').resize((160,bottom-top+1),Image.Resampling.NEAREST));img=np.full((214,160,3),6,np.uint8);lo,hi=max(top,29),min(bottom+1,243)
   if lo<hi:img[lo-29:hi-29]=arr[lo-top:hi-top]
   obs=pixels(img);events=[];counts['frames']+=1;counts['raster_'+str(lines)]+=1;rr=rooms[q['room']];maxscore=max(maxscore,q['score']);active=q['mode']<128 and q['lives']>0 and q['done']==0
   if active:counts['active']+=1;rr['active']+=1
   if f>1:v.stdin.write(img.tobytes())
   if old:
    for name,yes in [('exit',q['done']==1 and old['done']!=1),('death',q['done']>=3 and old['done']<3),('pickup',q['key']==2 and old['key']==1),('drop',q['key']==1 and old['key']==0),('unlock',q['unlock'] and not old['unlock']),('shot',q['shot'] and not old['shot']),('restart',old['lives']==0 and q['lives']>0),('life_increase',q['lives']>old['lives']>0)]:
     if yes:events.append(name)
    if active and old['done']==0 and old['room']==q['room'] and old['mode']<128:events+=['kill']*sum(x[2]==255 and y[2]!=255 for x,y in zip(old['npcs'],q['npcs']))
    if active and direction and not fire and q['player']==old['player']:counts['blocked_or_still']+=1
    if old['mode']<128 and old['lives']>0 and old['done']==0:
     counts['vision_checks']+=1;counts['map_match']+=int(obs['room']==old['room']);counts['player_match']+=int(obs['player'] is not None and d(obs['player'],old['player'])<=1)
     if obs['key'] is not None and old['keypos'] is not None:counts['visible_key_checks']+=1;counts['visible_key_match']+=int(d(obs['key'],old['keypos'])<=1)
   if f>1 and lines!=262:events.append('bad_raster')
   for n in pending:Image.fromarray(img).save(o/f'event-{n}-after.png')
   pending=[]
   if events and saved<120:
    if prev is not None:Image.fromarray(prev).save(o/f'event-{f}-before.png')
    Image.fromarray(img).save(o/f'event-{f}-during.png');pending.append(f);saved+=1
   for e in events:counts[e]+=1;rr[e]+=1
   log.write(json.dumps(dict(frame=f,lines=lines,action=last,state=q,visual=obs,policy=dict(held=agent.held,key=agent.key,target=agent.target),events=events),separators=(',',':'))+'\n');old=q
   if events or f%300==0:print(a.style,a.seed,f,events,q['room'],q['score'],q['lives'],dict(counts),flush=True)
finally:v.stdin.close();assert v.wait()==0
rows=list(csv.DictReader((o/'tia.frames.csv').open()));ends=[int(x['samples']) for x in rows[:counts['frames']]];assert len(ends)==counts['frames'];good=all(int(x['scanlines'])==262 for x in rows[1:counts['frames']]) and all(b-a==524 for a,b in zip(ends,ends[1:]));pcm=(o/'tia.s16le').read_bytes()[ends[0]*2:ends[-1]*2];(o/'tia-trimmed.s16le').write_bytes(pcm);samples=np.frombuffer(pcm,dtype='<i2').astype(np.int32)
if good:subprocess.run(['ffmpeg','-v','error','-y','-i',str(o/'raw-video.mkv'),'-f','s16le','-ar','31469','-ac','1','-i',str(o/'tia-trimmed.s16le'),'-c:v','copy','-c:a','flac',str(o/'gameplay-native.mkv')],check=True)
(o/'summary.json').write_text(json.dumps(dict(counts=counts,rooms=rooms,scoremax=maxscore,final=old,audio=dict(sync=good,samples=len(samples),peak=int(np.max(np.abs(samples))),clip=int(np.sum(np.abs(samples)>=32767)),pcm_sha=hashlib.sha256(pcm).hexdigest())),indent=2));(o/'SHA256SUMS.txt').write_text(''.join(f'{sha(x)}  {x.name}\n' for x in sorted(o.iterdir()) if x.is_file() and x.name!='SHA256SUMS.txt'))
