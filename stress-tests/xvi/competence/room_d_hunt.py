#!/usr/bin/env python3
'''Cold boot exact joystick prefix, followed by neutral input; no state writes. Post-action diagnostics only.'''
import argparse,gzip,hashlib,json,os,sys,time
from collections import Counter
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--runtime',type=Path,required=True);p.add_argument('--trace',type=Path,required=True);p.add_argument('--variant',choices=['B','HUD','DEATH'],required=True);p.add_argument('--trigger-shot',action='store_true');p.add_argument('--prefix',type=int,default=1000);p.add_argument('--neutral',type=int,default=6000);p.add_argument('--out',type=Path,required=True);a=p.parse_args();o=a.out.resolve();o.mkdir(parents=True,exist_ok=False);sys.path.insert(0,str(a.source/'rom/fullgame'));import capture;capture.record=lambda *args,**kwargs:None
from capture import Session
from replay import peek
from door_trial import controller
from aperture_audit import TV
sha=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
rom=a.runtime/(a.variant+'.bin');em=a.runtime/'observer';expected={'B':'afbcb864e7a0dcb017cc60d9c3fbb008687666d60134a9d7d0c76e82b3469149','HUD':'e22b375c3a0b8d3776c94f080436dc1a918cefdf077988df405fd47a5fea5390','DEATH':'204861e660d8c771157135e229ea395ffe89da7c1ef2aa23f397a5cbf9691248'};assert sha(rom)==expected[a.variant] and sha(em)=='9f61c0e53ddbea8e0707a24f652274c5e9dc2460f343f06157bc4af42fbbdc5a'
with gzip.open(a.trace,'rt') as f: prefix=[json.loads(next(f)) for _ in range(a.prefix)]
(o/'identity.json').write_text(json.dumps(dict(variant=a.variant,source_trace_sha=sha(a.trace),rom_sha=sha(rom),observer_sha=sha(em),prefix_frames=a.prefix,neutral_frames=a.neutral,trigger_shot=a.trigger_shot),indent=2));os.environ['LMO_PCM_PREFIX']=str(o/'tia');last=(None,False);counts=Counter();pos=Counter();npos=[set() for _ in range(4)];dist=[];first=None;final=None;diff=[]
with Session([str(em),'HEADLESS',str(rom)],'room-D-neutral',session_limit=7200) as s,gzip.open(o/'trace.jsonl.gz','wt') as log:
 s.receive(time.monotonic()+30);(o/'emulator.txt').write_bytes(s.command('VERSION REVISION')+s.command('CARTRIDGE MAPPER'))
 for i in range(a.prefix+a.neutral):
  action=tuple(prefix[i]['action']) if i<a.prefix else ('RIGHT',True) if a.trigger_shot and i==a.prefix else (None,False)
  if action[0]!=last[0]:controller(s,action[0])
  if action[1]!=last[1]:s.command('STICK LEFT '+('FIRE' if action[1] else 'NOFIRE'))
  last=action;s.command('STEP FRAME');b=TV.fullmatch(s.command('TV FRAME').decode());assert b;lines=int(b[3]);z=peek(s,[0x80,0x81,0x84,0x85,0x86,0xa9,0xac,0xaa,0xab,0xba,0xaf,0xb3,*range(0x91,0x95),*range(0x96,0x9a),*range(0xa0,0xa4),0x280,0x0c,0x88,0x90,0xdf]);q=dict(player=z[:2],shot=z[2],projectile=z[3:5],mode=z[5],lives=z[6],score=z[7]+256*z[8],room=z[9],key=z[10]&127,done=z[11],npcs=[list(n) for n in zip(z[12:16],z[16:20],z[20:24])],pins=z[24:26]);counts['raster_'+str(lines)]+=1
  hunt,clock,audio_ticks=z[26:29]
  if i<a.prefix:
   if q!=prefix[i]['state'] or lines!=prefix[i]['scanlines']:diff.append(i)
  else:
   assert q['pins']==([127,0] if a.trigger_shot and i==a.prefix else [255,128]),(i,q)
   counts['hunt_'+str(hunt)]+=1
   counts['neutral_frames']+=1;pos[tuple(q['player'])]+=1;counts['alive_'+str(sum(n[2]==255 for n in q['npcs']))]+=1
   if first is None:first=q
   if q['room']!=first['room'] or q['lives']!=first['lives'] or q['done']!=0:counts['neutral_state_change']+=1
   for j,n in enumerate(q['npcs']):
    if n[2]==255:npos[j].add(tuple(n[:2]));dist.append(max(abs(n[0]-q['player'][0]),abs(n[1]-q['player'][1])))
  if i in (a.prefix-1,a.prefix,a.prefix+59,a.prefix+599,a.prefix+a.neutral-1):s.command(f'SCREENSHOT {o}/frame-{i}.png')
  log.write(json.dumps(dict(frame=i,action=action,scanlines=lines,state=q,hunt=hunt,frame_clock=clock,audio_ticks=audio_ticks),separators=(',',':'))+'\n');final=q
  if i%1000==0:print(i,q,flush=True)
result=dict(counts=counts,prefix_divergences=diff,first_neutral_state=first,final_state=final,neutral_player_positions=pos.most_common(),live_npc_unique_positions=[len(x) for x in npos],minimum_chebyshev_distance=min(dist,default=None),maximum_chebyshev_distance=max(dist,default=None));(o/'summary.json').write_text(json.dumps(result,indent=2));(o/'SHA256SUMS.txt').write_text(''.join(f'{sha(x)}  {x.name}\n' for x in sorted(o.iterdir()) if x.is_file() and x.name!='SHA256SUMS.txt'));print('DONE',json.dumps(result),flush=True)
