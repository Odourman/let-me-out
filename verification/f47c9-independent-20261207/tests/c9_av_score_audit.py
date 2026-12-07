#!/usr/bin/env python3
"""Read-only independent arithmetic audit over authentic C9 video-session telemetry.
Developed from user-approved R model. Vendor raw rows are OBSERVATIONS, not direct emulator witness.
"""
import json,collections,hashlib,subprocess,re,wave,struct
from pathlib import Path
R=Path(__file__).resolve().parents[1];RAW=R.parent/'av/video/score-audit.jsonl';MP4=R.parent/'av/gameplay-native-tia.mp4';WAV=R.parent/'av/tia-native.wav'
rows=[json.loads(line) for line in RAW.open()];assert len(rows)==18041
counts=collections.Counter();fail=[];events=[]
def check_q(q,tag):
 assert 0<=q['S']<=65535 and 0<=q['P']<=65535 and 0<=q['G']<=131,(tag,q)
 assert q['G']==q['S']//500,(tag,'bonus gate mismatch',q)
 assert q['best']>=q['S'],(tag,'best below committed',q)
 if q['mode']<128 and q['lives']>0 and q['done']==0:
  killed=sum(x<128 for x in q['life'])
  expected=min(65535,q['S']+max(0,120*int(q['key']==2)-60*killed))
  assert q['P']==expected,(tag,'visible score mismatch',expected,q)
 else:assert q['P']==q['S'],(tag,'nonplaying score mismatch',q)
for i,r in enumerate(rows):
 n=r['frame'];assert n==i+2,n
 b,a=r['before'],r['after'];check_q(b,(n,'before'));check_q(a,(n,'after'))
 assert all(0<=v<=255 for v in r['pins'])
 if i and rows[i-1]['after']!=b:fail.append((n,'recorded states not adjacent'))
 if a['S']!=b['S']:
  if a['S']>b['S']:
   assert b['done']==0 and a['done']==1 and b['key']==2,(n,'unearned score commit',b,a)
   alive=sum(v==255 for v in b['life']);expected=min(65535,b['S']+60*alive)
   assert a['S']==expected,(n,'wrong roster award',b,a,expected)
   counts['actual_positive_commits']+=1
  else:
   assert a['S']==0 and a['G']==0 and a['lives']==3,(n,'unexpected nonnewgame score loss',b,a)
   counts['newgame_score_reset']+=1
 if b['done']==0 and a['done']==1:
  assert a['S']==min(65535,b['S']+60*sum(x==255 for x in b['life'])),(n,'all-kill/partial exit mismatch',b,a)
  counts['actual_exit_events']+=1
 if a['G']>b['G']:
  assert a['S']>b['S'] and a['done']==1 and b['done']==0,(n,'extra life from preview',b,a)
  delta=a['G']-b['G'];assert a['lives']==b['lives']+delta,(n,'wrong bonus life',b,a)
  counts['real_bonus_crossings']+=delta
 if a['G']<b['G']:
  assert a['S']==0 and a['lives']==3,(n,'same bonus gate rewarded twice or rolled back',b,a)
 if a['best']<b['best']:fail.append((n,'best decreased'))
 if a['best']>b['best']:
  assert b['done']==0 and a['done']==1 and a['best']==a['S'],(n,'record provisional best',b,a)
  counts['new_record_commits']+=1
 if a['P']>b['P']:counts['visible_score_increases']+=1
 if a['P']<b['P']:counts['visible_score_decreases']+=1
 if b['lives']>a['lives'] and a['S']==b['S']:counts['deaths']+=b['lives']-a['lives']
 if a['lives']==3 and b['lives']==0:counts['restarts']+=1
 if a['mode']<128 and a['done']==0 and a['lives']>0:counts['active']+=1
 assert r['kind'] in {'gameplay-score-pixels','gameover-score-and-best-pixels','ready-menu-no-score'},r['kind'];counts['audit_kind_'+r['kind']]+=1
assert not fail,fail[:10]
probe=subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=nb_frames,duration,r_frame_rate,codec_name','-of','json',str(MP4)]);video=json.loads(probe)['streams'][0]
assert int(video['nb_frames'])==18006
proba=subprocess.check_output(['ffprobe','-v','error','-select_streams','a:0','-show_entries','stream=codec_name,duration,sample_rate','-of','json',str(MP4)]);audio=json.loads(proba)['streams'][0]
assert int(audio['sample_rate'])==32000
with wave.open(str(WAV)) as w: wav=dict(channels=w.getnchannels(),frames=w.getnframes(),rate=w.getframerate(),duration=w.getnframes()/w.getframerate())
report={'source_classification':'DEVELOPER_CAPTURED_DATA_INDEPENDENTLY_REPARSED_NOT_NEW_OWN_EMULATOR','raw_records':len(rows),'first_frame':rows[0]['frame'],'last_frame':rows[-1]['frame'],'raw_sha256':hashlib.sha256(RAW.read_bytes()).hexdigest(),'counts':dict(counts),'video_encoded_frames':int(video['nb_frames']),'video_duration':video['duration'],'video_h264':video['codec_name'],'video_sha256':hashlib.sha256(MP4.read_bytes()).hexdigest(),'audio':audio,'wav':wav,'observation_rows_vs_encoded_frames_different':len(rows)!=int(video['nb_frames'])}
(R/'results/c9-av-raw-audit.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
