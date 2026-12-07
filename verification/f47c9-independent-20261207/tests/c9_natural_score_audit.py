#!/usr/bin/env python3
"""Independent, read-only score/bonus audit over OUR new controller-only C9 Gopher run.
No fixture RAM injection; requirements from MAIN user authorization.
"""
import collections,hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
p=R/'results/natural-9312-final/independent-score-telemetry.jsonl'
rows=[json.loads(line) for line in p.open()]
assert rows and len(rows)==4517
counter=collections.Counter();errors=[];samples=[]
def check(s,frame,side):
 assert 0<=s['S']<=65535 and 0<=s['P']<=65535 and 0<=s['G']<=131,(frame,side,'range',s)
 assert s['best']>=s['S'],(frame,side,'best below committed',s)
 assert s['G']==s['S']//500,(frame,side,'gate mismatches permanently scored threshold',s)
 if s['mode']<128 and s['lives']>0 and s['done']==0:
  killed=sum(v<128 for v in s['life'])
  expect=min(65535,s['S']+max(0,120*int(s['key']==2)-60*killed))
  assert s['P']==expect,(frame,side,'provisional wrong',expect,s)
 else:
  assert s['P']==s['S'],(frame,side,'non-gameplay P!=S',s)
for i,r in enumerate(rows):
 n=r['frame'];assert n==i+1,(n,i)
 b,a=r['before'],r['after'];check(b,n,'before');check(a,n,'after')
 if i and rows[i-1]['after']!=b:errors.append((n,'not adjacent states'))
 assert r['raster']==(35 if n==1 else 262),(n,'wrong scanlines',r['raster'])
 if a['mode']<128 and a['lives']>0 and not a['done']:counter['active']+=1
 if b['done']==0 and a['done']==1:
  assert b['key']==2,(n,'exit without pickup')
  alive=sum(v==255 for v in b['life'])
  expect=min(65535,b['S']+60*alive)
  assert a['S']==expect,(n,'exit wrong permanent award',a['S'],expect)
  counter['physical_room_exits']+=1
  counter[f'exit_alive_{alive}']+=1
  if a['S']>b['S']:counter['positive_score_commits']+=1
  samples.append({'frame':n,'event':'exit','S0':b['S'],'S1':a['S'],'alive':alive,'bonus_gate_change':a['G']-b['G']})
 elif a['S']!=b['S']:
  assert a['S']==0 and a['G']==0,(n,'unexpected permanent score change')
  counter['new_game_reset']+=1
 if a['G']>b['G']:
  assert a['S']>b['S'] and a['done']==1 and b['done']==0,(n,'bonus from provisional')
  assert a['lives']-b['lives']==a['G']-b['G'],(n,'wrong number bonus lives')
  counter['new_bonus_lives']+=a['G']-b['G']
 if a['best']>b['best']:
  assert a['done']==1 and b['done']==0 and a['best']==a['S'],(n,'record from provisional')
  counter['best_updates']+=1
 if b['P']<a['P']:counter['visible_score_increases']+=1
 if b['P']>a['P']:counter['visible_score_decreases']+=1
 if b['lives']>a['lives'] and a['S']==b['S']:counter['life_losses']+=b['lives']-a['lives']
 if a['mode']==11:counter['frames_tier_11']+=1
 if a['mode']<128:counter['frames_any_tier']+=1
 if a['mode']>=128:counter['frames_menu_or_gameover']+=1
assert not errors,errors[:10]
result={'classification':'VERIFIER_OWN_COLDSTART_CONTROLLER_ONLY_GOPHER0572','ROM_SHA256':'e9cfc8f6951a71997d87efdeefa4156044d6494c53d53105ca3c0f20b14899c2','raw_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'frames':len(rows),'startup_35':1,'regular_262':len(rows)-1,'checks':'PASS','counters':dict(counter),'selected_events':samples,'limitations':['No natural 2nd independent held-out seed; single successful policy, not human balance proof','Input stimulus adapted from developer controller-only policy and corrected to independently observe $A4 preview, exact gameplay through real emulator','state records expose observation, not formal physical cycle WCET']}
out=R/'results/c9-natural-score-audit.json';out.write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
