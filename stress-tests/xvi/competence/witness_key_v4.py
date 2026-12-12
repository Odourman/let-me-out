#!/usr/bin/env python3
"""Paired historical cold joystick replay followed by live RGB-only v4 control.
The archived RAM fields are compared only at the handoff and never passed into Agent.
The continuation is adaptive, not an entirely adaptive cold-start session.
"""
import argparse,csv,gzip,hashlib,json,os,subprocess,time
from pathlib import Path
from collections import Counter
from PIL import Image
import numpy as np
from vision_agent_v4 import Agent,pixels
from vision_agent import P
from replay import peek
from door_trial import controller
from aperture_audit import TV
import capture
capture.record=lambda *a,**k:None
from capture import Session
p=argparse.ArgumentParser();p.add_argument('--style',required=True);p.add_argument('--trace',type=Path,required=True);p.add_argument('--prefix',type=int,required=True);p.add_argument('--frames',type=int,default=1200);p.add_argument('--out',type=Path,required=True);a=p.parse_args();o=a.out.resolve();o.mkdir(parents=True,exist_ok=False)
r=P/'runtime';sha=lambda b:hashlib.sha256(b).hexdigest();rom=r/'HUD.bin';assert sha(rom.read_bytes())=='e22b375c3a0b8d3776c94f080436dc1a918cefdf077988df405fd47a5fea5390';assert sha((r/'observer').read_bytes())=='9f61c0e53ddbea8e0707a24f652274c5e9dc2460f343f06157bc4af42fbbdc5a'
with gzip.open(a.trace,'rt') as f: prefix=[json.loads(next(f)) for _ in range(a.prefix)]
assert prefix[-1]['frame']==a.prefix
(o/'identity.json').write_text(json.dumps(dict(style=a.style,policy='v4',variant='HUD',prefix_frames=a.prefix,continuation_frames=a.frames,source_trace_sha=sha(a.trace.read_bytes()),rom_sha=sha(rom.read_bytes()),observer_sha=sha((r/'observer').read_bytes()),mode='replay_then_adaptive_RGB_only'),indent=2));os.environ['LMO_PCM_PREFIX']=str(o/'tia');agent=Agent(a.style,0);last=(None,False);counts=Counter();before=None

def apply(s,action):
 global last
 if action[0]!=last[0]:controller(s,action[0])
 if action[1]!=last[1]:s.command('STICK LEFT '+('FIRE' if action[1] else 'NOFIRE'))
 last=action;s.command('STEP FRAME')

def state(s):
 b=TV.fullmatch(s.command('TV FRAME').decode());assert b;top,bottom,lines=map(int,b.groups());z=peek(s,[0x80,0x81,0x84,0x85,0x86,0xa9,0xac,0xaa,0xab,0xba,0xaf,0xb3,0xb2,*range(0x91,0x95),*range(0x96,0x9a),*range(0xa0,0xa4),0x280,0x0c]);k=peek(s,[0xb0,0xb1]) if z[10]&127==1 else None
 return dict(player=z[:2],shot=z[2],projectile=z[3:5],mode=z[5],lives=z[6],score=z[7]+256*z[8],room=z[9],key=z[10]&127,done=z[11],unlock=z[12],npcs=[list(n) for n in zip(z[13:17],z[17:21],z[21:25])],pins=z[25:27],keypos=k),(top,bottom,lines)

def image(s,extent):
 top,bottom,lines=extent;tmp=o/'current.png';s.command('SCREENSHOT '+str(tmp));arr=np.asarray(Image.open(tmp).convert('RGB').resize((160,bottom-top+1),Image.Resampling.NEAREST));img=np.full((214,160,3),6,np.uint8);lo,hi=max(top,29),min(bottom+1,243)
 if lo<hi:img[lo-29:hi-29]=arr[lo-top:hi-top]
 return img

with Session([str(r/'observer'),'HEADLESS',str(rom)],'key-witness-v4',session_limit=7200) as s:
 s.receive(time.monotonic()+30);(o/'emulator.txt').write_bytes(s.command('VERSION REVISION')+s.command('CARTRIDGE MAPPER'))
 for x in prefix:apply(s,tuple(x['action']))
 old,extent=state(s);assert old==prefix[-1]['state'],(old,prefix[-1]['state']);assert extent[2]==prefix[-1]['lines']==262
 before=old;img=image(s,extent);Image.fromarray(img).save(o/'handoff.png');obs=pixels(img)
 (o/'handoff.json').write_text(json.dumps(dict(matched=True,archived=prefix[-1]['state'],observed=old,visual=obs,old_policy=prefix[-1]['policy']),indent=2))
 v=subprocess.Popen(['ffmpeg','-v','error','-y','-threads','1','-f','rawvideo','-pix_fmt','rgb24','-s','160x214','-r','31469/524','-i','-','-c:v','ffv1','-threads','1','-pix_fmt','bgr0',str(o/'raw-video.mkv')],stdin=subprocess.PIPE)
 try:
  with gzip.open(o/'continuation.jsonl.gz','wt') as log:
   for f in range(1,a.frames+1):
    action=agent.act(obs,f);apply(s,action);q,extent=state(s);img=image(s,extent);obs=pixels(img);events=[];counts['frames']+=1;counts['raster_'+str(extent[2])]+=1
    for name,yes in [('exit',q['done']==1 and old['done']!=1),('pickup',q['key']==2 and old['key']==1),('unlock',q['unlock'] and not old['unlock']),('death',q['done']>=3 and old['done']<3),('restart',old['lives']==0 and q['lives']>0),('life_increase',q['lives']>old['lives']>0)]:
     if yes:events.append(name);counts[name]+=1
    pin=255-{'LEFT':64,'RIGHT':128,'UP':16,'DOWN':32,None:0}[action[0]];assert q['pins'][0]==pin and bool(q['pins'][1]&128)==(not action[1])
    v.stdin.write(img.tobytes());log.write(json.dumps(dict(frame=f,absolute_frame=a.prefix+f,lines=extent[2],action=action,state=q,visual=obs,policy=dict(held=agent.held,belief=agent.belief,quiet=agent.quiet,target=agent.target),events=events),separators=(',',':'))+'\n')
    if f%60==0:log.flush()
    if events:Image.fromarray(img).save(o/f'event-{f}.png');print(f,events,q['room'],q['score'],agent.belief,flush=True)
    old=q
 finally:v.stdin.close();assert v.wait()==0
rows=list(csv.DictReader((o/'tia.frames.csv').open()));assert len(rows)>=a.prefix+a.frames;tail=rows[a.prefix:a.prefix+a.frames];start=int(rows[a.prefix-1]['samples']);ends=[int(x['samples']) for x in tail];good=all(int(x['scanlines'])==262 for x in tail) and all(b-a==524 for a,b in zip([start]+ends[:-1],ends));pcm=(o/'tia.s16le').read_bytes()[start*2:ends[-1]*2];assert len(pcm)==a.frames*524*2;(o/'tia-continuation.s16le').write_bytes(pcm)
if good:subprocess.run(['ffmpeg','-v','error','-y','-i',str(o/'raw-video.mkv'),'-f','s16le','-ar','31469','-ac','1','-i',str(o/'tia-continuation.s16le'),'-c:v','copy','-c:a','flac',str(o/'gameplay-native.mkv')],check=True)
summary=dict(counts=dict(counts),prefix_match=True,first=before,final=old,audio=dict(sync=good,samples=len(pcm)//2,pcm_sha=sha(pcm)),first_exit_pass=counts['exit']>0 and counts['unlock']>0)
(o/'summary.json').write_text(json.dumps(summary,indent=2));(o/'SHA256SUMS.txt').write_text(''.join(f'{sha(x.read_bytes())}  {x.name}\n' for x in sorted(o.iterdir()) if x.is_file() and x.name!='SHA256SUMS.txt'));print('WITNESS_RESULT',json.dumps(summary),flush=True)
