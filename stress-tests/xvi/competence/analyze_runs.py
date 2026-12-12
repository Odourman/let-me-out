#!/usr/bin/env python3
'''Audit actual completed traces, native frame/sample identity, event-onset registers and missing campaign identities.'''
import argparse,csv,gzip,hashlib,json,statistics,subprocess
from collections import Counter,defaultdict
from pathlib import Path
import numpy as np
STYLES='beginner casual expert speedrunner pacifist destroyer score-hunter survivor camper panic explorer saboteur'.split()
VARS=['B','HUD','DEATH'];EXPECTED={(v,s,m,seed):n for v in VARS for s in STYLES for m,seed,n in [('adaptive',101,72120),('adaptive',307,6000),('matched',401,6000),('matched',409,6000)]}
ATTACK={'shot':(12,14,5),'kill':(12,19,8),'pickup':(12,14,6),'unlock':(12,19,5),'exit':(12,12,7),'death':(12,19,8),'life_increase':(12,29,6)}
def sha(b):return hashlib.sha256(b).hexdigest()
def analyze(p,check_media):
 i=json.loads((p/'identity.json').read_text());s=json.loads((p/'summary.json').read_text());t=list(map(json.loads,gzip.open(p/'trace.jsonl.gz','rt')));assert len(t)==s['counts']['frames'],p
 first=t[0]['frame'];assert [x['frame'] for x in t]==list(range(first,first+len(t))),p
 evmap={'shot_start':'shot','npc_live_to_nonlive':'kill','key_pickup':'pickup','key_drop':'drop','extra_life_or_reset':'life_increase'}
 rows=list(csv.DictReader((p/'tia.frames.csv').open())) if (p/'tia.frames.csv').is_file() else [];c=Counter();evidence=[];room=defaultdict(Counter);events=[];longest=0;last=0;life_segments=[];active=0;scoremax=0;bad=[];starts=0;lastpos=None;prev=None;death_count=0;inputdigest=hashlib.sha256();state_digest=hashlib.sha256()
 for n,x in enumerate(t):
  q=x['state'];lines=x.get('lines',x.get('scanlines'));r=q['room'];act=q['mode']<128 and q['lives']>0 and q['done']==0 and lines==262;room[r]['frames']+=1;room[r]['active']+=int(act);active+=int(act);scoremax=max(scoremax,q['score']);inputdigest.update(json.dumps(x['action'],separators=(',',':')).encode()+b'\n');state_digest.update(json.dumps([lines,q],sort_keys=True,separators=(',',':')).encode()+b'\n')
  if lines!=262 and n:bad.append([x['frame'],lines])
  if act and prev and prev['room']==r and q['player']==prev['player'] and x['action'][0] and not x['action'][1]:last+=1;longest=max(longest,last)
  else:last=0
  if act:life_segments.append(0) if not life_segments else None;life_segments[-1]+=1
  ev=[evmap.get(z,z) for z in x['events']]
  if 'death' in ev:death_count+=1;life_segments.append(0)
  for z in ev:
   if z.startswith('npc_absent_candidate_'):c['sampled_absence_candidates']+=1;continue
   c[z]+=1;room[r][z]+=1
   if z not in ('blocked_or_still',):events.append(dict(frame=x['frame'],room=r,event=z,score=q['score'],lives=q['lives']))
   if z in ATTACK and n<len(rows):
    row=rows[n];reg=tuple(int(row[k]) for k in ('AUDC0','AUDF0','AUDV0'));exp=ATTACK[z];exp=(12,8,8) if z=='death' and i.get('variant')=='DEATH' else exp
    good=reg==exp;c[z+'_attack_observed']+=int(good);c[z+'_attack_not_observed']+=int(not good)
    if z=='shot' and not good:
     prevreg=tuple(int(rows[n-1][k]) for k in ('AUDC0','AUDF0','AUDV0')) if n else None
     evidence.append(dict(frame=x['frame'],room=r,shot_attack_missing=True,actual=reg,previous=prevreg,simultaneous=[v for v in ev if v!='shot']))
  prev=q
 duration=sum(x.get('lines',x.get('scanlines'))==262 for x in t)*524/31469;result=dict(identity=i,actual_frames=len(t),regular_frames=round(duration*31469/524),active_frames=active,active_seconds=active*524/31469,scoremax=scoremax,counts=dict(c),rooms={str(k):dict(v) for k,v in room.items()},events=events,shot_audio_witnesses=evidence,raster_deviations=bad,longest_directional_still=longest,input_sha=inputdigest.hexdigest(),state_sha=state_digest.hexdigest(),life_active_segments=[max(0,n) for n in life_segments])
 if rows:
  assert len(rows)>=len(t),(p,len(rows),len(t));rows=rows[:len(t)];ends=[int(x['samples']) for x in rows];raw=(p/'tia.s16le').read_bytes();assert len(raw)>=ends[-1]*2;pcm=raw[ends[0]*2:ends[-1]*2];samples=np.frombuffer(pcm,'<i2').astype(np.int32);sync=all(int(r['scanlines'])==262 for r in rows[1:]) and all(b-a==524 for a,b in zip(ends,ends[1:]));result['audio']=dict(sync=sync,samples=len(samples),pcm_sha=sha(pcm),peak=int(np.max(abs(samples))),rms=float(np.sqrt(np.mean(samples.astype(float)**2))),zero_fraction=float(np.mean(samples==0)),clip=int(np.sum(abs(samples)>=32767)),music_frames=sum(int(x['AUDV1'])>0 for x in rows[1:]),effect_frames=sum(int(x['AUDV0'])>0 for x in rows[1:]))
  v=p/'gameplay-native.mkv'
  if v.is_file() and check_media:
   probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',str(v)]));vs=next(x for x in probe['streams'] if x['codec_type']=='video');decoded=subprocess.check_output(['ffmpeg','-v','error','-i',str(v),'-map','0:a:0','-f','s16le','-acodec','pcm_s16le','-']);result['media']=dict(video_frames=int(vs['nb_read_frames']),expected_frames=len(t)-1,pcm_identical=decoded==pcm,duration=float(probe['format']['duration']),file_sha=sha(v.read_bytes()));assert result['media']['video_frames']==len(t)-1 and decoded==pcm,p
 return result

def main():
 p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('out',type=Path);p.add_argument('--campaign',action='store_true');p.add_argument('--verify-media',action='store_true');a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True);data=[];partial=[];seen=set()
 for f in sorted(a.root.rglob('identity.json')):
  root=f.parent;i=json.loads(f.read_text());ident=(i.get('variant'),i.get('style'),i.get('mode'),i.get('seed'))
  if not (root/'summary.json').is_file() or not (root/'trace.jsonl.gz').is_file():partial.append(dict(path=str(root),identity=i,reason='missing complete summary or trace'));continue
  try:r=analyze(root,a.verify_media);r['path']=str(root);data.append(r)
  except Exception as e:partial.append(dict(path=str(root),identity=i,reason=repr(e)));continue
  if a.campaign:
   if ident in seen:partial.append(dict(path=str(root),identity=i,reason='duplicate identity'))
   if ident in EXPECTED and r['regular_frames']==EXPECTED[ident]:seen.add(ident)
   else:partial.append(dict(path=str(root),identity=i,reason='unexpected identity or frame count'))
 (a.out/'audit.json').write_text(json.dumps(dict(completed=data,partial=partial,missing=[list(x)+[EXPECTED[x]] for x in sorted(set(EXPECTED)-seen)] if a.campaign else []),indent=2));print('audited',len(data),'partial',len(partial),'campaign complete',len(seen),'missing',144-len(seen) if a.campaign else 'not applicable')
 for r in data:
  c=r['counts'];print(Path(r['path']).name,r['regular_frames'],r['active_frames'],r['scoremax'],c.get('exit',0),c.get('pickup',0),c.get('unlock',0),c.get('shot',0),c.get('shot_attack_not_observed',0),r.get('audio',{}).get('sync'))
if __name__=='__main__':main()
