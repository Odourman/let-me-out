"""Independent bounded chronology audit over observer-native frame records."""
import json,sys,collections,hashlib
from pathlib import Path
def dec(xs):
 assert all((v&15)<10 and (v>>4)<10 for v in xs),xs
 return sum(((v>>4)*10+(v&15))*100**i for i,v in enumerate(xs))
def state(a):
 s=a[42]+256*a[43];bcd=dec(a[96:99]);assert s==bcd,(s,bcd)
 p=dec([a[36],a[119],a[71]]) if a[41]<128 and a[44] and a[51]==0 else s
 return {'S':s,'P':p,'G':a[99],'best':dec([a[72],a[79],a[86]]),'lives':a[44],'key':a[47],'done':a[51],'mode':a[41],'life':a[32:36],'room':a[58]}
all_results={}
for path in map(Path,sys.argv[1:]):
 counts=collections.Counter();errs=[];states=collections.Counter(); rooms=collections.Counter();sp=255;mins={'wait':None,'over':None,'tail':None};maxscore=0;last=None
 with path.open() as f:
  for line in f:
   r=json.loads(line);i=r['index'];counts['frames']+=1;counts['raster_'+str(r['raster'])]+=1;sp=min(sp,r['sp_min']);counts['bad']+=bool(r.get('bad'))
   for k in mins:
    value=r[k]
    if value>=0:mins[k]=value if mins[k] is None else min(mins[k],value)
   try:
    before=state(r['before']);after=state(r['post']);maxscore=max(maxscore,after['S']);rooms[after['room']]+=1
    reset=bool(r['input'][2]);active=before['mode']<128 and before['lives']>0 and before['done']==0
    states['ready_menu' if before['mode']>=128 else 'gameover' if not before['lives'] else 'death_animation' if before['done']>=3 else 'exit_transition' if before['done'] else 'gameplay']+=1
    if reset:counts['reset_pressed']+=1;last=after;continue
    if active and after['done']>=3 or active and after['lives']<before['lives']:
     counts['death']+=1;assert after['P']==after['S']==before['S'],('death rollback',before,after)
    elif active:
     p=before['P'];kills=sum(x>=128 and y<128 for x,y in zip(before['life'],after['life']));counts['kills']+=kills
     for _ in range(kills):p=max(0,p-60)
     if before['key']==1 and after['key']==2:p=min(65535,p+120);counts['pickup']+=1
     if after['done']==1:p=min(65535,p+120);counts['exit']+=1
     assert after['P']==p,('preview chronology',before,after,p)
     assert after['S']==(p if after['done']==1 else before['S']),('commit chronology',before,after,p)
    if after['G']>before['G']:counts['gates_awarded']+=after['G']-before['G']
    if before['lives']==0 and after['lives']==3:counts['restart']+=1
    assert 0<=after['P']<=65535 and after['G']>=after['S']//500 and after['best']>=after['S'],('invariant',before,after)
    last=after
   except (AssertionError,ValueError,TypeError) as e:
    counts['oracle_disagreement']+=1
    if len(errs)<20:errs.append({'frame':i,'reason':str(e),'input':r['input'],'before':r['before'],'post':r['post']})
 result={'input':str(path),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'counts':dict(counts),'states':dict(states),'rooms':dict(rooms),'min_sp':hex(sp),'minima':mins,'max_committed_score':maxscore,'first_disagreements':errs,'last':last,'limits':'Observer native RAM trace; score chronology is separate Python oracle; reset-held events skipped; oracle disagreements require triage, not automatically product defects. Wait counts to timer zero, over/tail are instrument-specific.'}
 all_results[path.parent.name]=result;print(json.dumps({k:v for k,v in result.items() if k!='first_disagreements'},sort_keys=True),flush=True)
Path('analysis/longplay-audit.json').write_text(json.dumps(all_results,indent=2)+'\n')
