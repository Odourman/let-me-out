#!/usr/bin/env python3
"""Aggregate completed evidence only. Missing runs are explicitly reported."""
import csv,gzip,json,sys,statistics,subprocess
from collections import defaultdict,Counter
from pathlib import Path
root,out=map(Path,sys.argv[1:]);out.mkdir(parents=True,exist_ok=True)
groups=defaultdict(list);matched=defaultdict(dict);rows=[];missing=[];clips=[]
for ident in sorted(root.rglob('identity.json')):
    p=ident.parent;i=json.loads(ident.read_text());s=p/'summary.json'
    if not s.exists():missing.append(str(p));continue
    a=json.loads(s.read_text());counts=a['counts'];audio=json.loads((p/'audio-summary.json').read_text()) if (p/'audio-summary.json').exists() else {}
    rec=dict(variant=i['variant'],style=i['style'],mode=i['mode'],seed=i['seed'],frames=counts['frames'],active=counts.get('active_frames',0),regular=counts.get('scanlines_262',0),scoremax=a['scoremax'],exits=counts.get('exit',0),deaths=counts.get('death',0),restarts=counts.get('restart',0),shots=counts.get('shot_start',0),key_pickups=counts.get('key_pickup',0),kills_proxy=counts.get('npc_live_to_nonlive',0),raster_deviations=counts.get('raster_deviation',0),input_sha256=a['input_sha256'],state_sha256=a['state_sha256'],pcm_sha256=audio.get('pcm_sha256',''),av_sync=audio.get('qualified_sync',False))
    rows.append(rec);groups[(i['variant'],i['style'],i['mode'])].append(rec)
    if i['mode']=='matched':matched[(i['style'],i['seed'])][i['variant']]=(rec,p)
    if i['variant']=='HUD' and i['mode']=='adaptive' and i['seed']==101 and (p/'preview.mp4').is_file():clips.append((i['style'],p/'preview.mp4'))
    (out/f"{i['variant']}-{i['style']}-{i['mode']}-{i['seed']}-rooms.json").write_text(json.dumps(a['rooms'],indent=2))
if rows:
    with (out/'runs.csv').open('w') as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
report={'complete_runs':len(rows),'expected_runs':144,'missing_or_partial':missing,'frames_by_variant':dict(Counter({v:sum(r['regular'] for r in rows if r['variant']==v) for v in ('B','HUD','DEATH')})),'groups':[],'matched':[]}
for k,r in sorted(groups.items()):
    d={'variant':k[0],'style':k[1],'mode':k[2],'n':len(r)}
    for m in ('scoremax','exits','deaths','restarts','shots','key_pickups','kills_proxy','active','raster_deviations'):
        z=[x[m] for x in r];d[m]={'median':statistics.median(z),'min':min(z),'max':max(z),'values':z}
    report['groups'].append(d)
for k,g in sorted(matched.items()):
    for v in ('HUD','DEATH'):
        if 'B' not in g or v not in g:continue
        a,ap=g['B'];b,bp=g[v]
        d=dict(style=k[0],seed=k[1],comparison='B/'+v,inputs_equal=a['input_sha256']==b['input_sha256'],observed_state_equal=a['state_sha256']==b['state_sha256'],pcm_equal=bool(a['pcm_sha256'] and a['pcm_sha256']==b['pcm_sha256']))
        if d['inputs_equal'] and not d['observed_state_equal']:
            with gzip.open(ap/'trace.jsonl.gz','rt') as fa,gzip.open(bp/'trace.jsonl.gz','rt') as fb:
                for x,y in zip(fa,fb):
                    x,y=json.loads(x),json.loads(y)
                    if (x['state'],x['scanlines'])!=(y['state'],y['scanlines']):
                        d['first_observed_divergence']={'B':x,'candidate':y};break
        report['matched'].append(d)
(out/'report.json').write_text(json.dumps(report,indent=2))
if clips:
    with (out/'montage-index.txt').open('w') as f:
        for i,(style,p) in enumerate(clips):f.write(f'{i*25:04d}s {style} HUD preview: {p.name}\n')
    concat=out/'concat.txt';concat.write_text(''.join("file '"+str(p.resolve()).replace("'","'\\''")+"'\n" for _,p in clips))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(concat),'-c','copy',str(out/'HUD-personality-preview-montage.mp4')],check=False)
print(json.dumps({k:v for k,v in report.items() if k not in ('groups','matched')},indent=2))
