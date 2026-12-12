import json,csv,gzip,collections,argparse
from pathlib import Path
# These exact tuples are from frozen music_v4.inc. Cue IDs overlap in onset,
# therefore use logged gameplay events too, never infer event identity solely from frequency.
ATTACK=(12,14,5)
E={'npc_live_to_nonlive':'destroy','death':'death','key_pickup':'pickup','unlock':'unlock','exit':'exit','extra_life_or_reset':'life','kill':'destroy','pickup':'pickup','life_increase':'life'}
TONES={'destroy':{(12,19,8),(12,29,4),(14,3,1)},'death':{(12,8,8),(12,19,8),(12,24,6),(12,29,3)},'pickup':{(12,14,6),(12,12,7),(12,9,5)},'unlock':{(12,19,5),(12,14,4),(12,14,2)},'exit':{(12,12,7),(12,9,7),(12,14,4)},'life':{(12,29,6),(12,24,7),(12,19,8)}}
p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('out',type=Path);a=p.parse_args();rows=[];w=[];tot=collections.Counter();
for f in sorted(a.root.rglob('tia.frames.csv')):
 path=f.parent;i=json.loads((path/'identity.json').read_text());i.setdefault('mode','supplement');q=list(map(json.loads,gzip.open(path/'trace.jsonl.gz','rt')));t=list(csv.DictReader(f.open()));assert len(t)>=len(q);regs=[tuple(int(r[k]) for k in ('AUDC0','AUDF0','AUDV0')) for r in t[:len(q)]];c=collections.Counter();lastcue=None
 for n,x in enumerate(q):
  events=x['events'];cues=[E[z] for z in events if z in E];previous=lastcue
  if cues:lastcue=(n,cues)
  if not ('shot_start' in events or 'shot' in events):continue
  c['shot']+=1
  if regs[n]==ATTACK:c['normal_attack']+=1;continue
  c['missing_attack']+=1;near=[(k,regs[k]) for k in range(n+1,min(n+5,len(regs))) if regs[k]==ATTACK and not any(x in q[k]['events'] for x in ('shot_start','shot'))]
  if cues and any(regs[n] in TONES.get(k,set()) for k in cues):label='same_frame_nonshot_cue_consistent'
  elif previous and n-previous[0]<=12 and any(regs[n] in TONES.get(k,set()) or (regs[n][2]==0 and regs[n-1] in TONES.get(k,set())) for k in previous[1]):label='prior_nonshot_cue_consistent'
  elif near:label='later_attack_without_new_logged_shot_1_to_4_frames'
  else:label='unresolved'
  c[label]+=1;w.append(dict(variant=i['variant'],style=i['style'],mode=i['mode'],seed=i['seed'],frame=x['frame'],room=x['state']['room'],current=regs[n],previous=regs[n-1] if n else None,next4=regs[n+1:n+5],previous_cue=previous,same_frame_cues=cues,label=label))
 rows.append(dict(identity=i,counts=dict(c)));tot.update(c)
print(json.dumps(tot,indent=2));a.out.write_text(json.dumps(dict(totals=tot,by_session=rows,witnesses=w,limitations='frame-boundary TIA tuple only, previous cue window 12 frames from source; consistent is not definitive cycle-level causation. Later observed normal attack does not prove causal delayed shot. Non-shot cue overlap inferred with actual events and register values. No claim of audibility.'),indent=2))
