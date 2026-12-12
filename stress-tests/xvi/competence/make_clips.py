#!/usr/bin/env python3
'''Lossless, frame/sample-aligned supplements. No audio normalization or replacement.'''
import json,gzip,subprocess
from pathlib import Path
P=Path(__file__).parent;R=P/'runs';O=P/'clips';O.mkdir(exist_ok=True)
def montage(name,segments):
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-filter_complex_threads','1'];filters=[];idx=[];offset=0
 for j,(run,start,end,label) in enumerate(segments):
  p=R/run/'gameplay-native.mkv';z=json.loads((R/run/'summary.json').read_text());n=z['counts']['frames']-1;start=max(0,start);end=min(n,end);assert end>start
  cmd+=['-threads','1','-i',str(p)];filters.append(f'[{j}:v]trim=start_frame={start}:end_frame={end},setpts=PTS-STARTPTS[v{j}];[{j}:a]atrim=start_sample={start*524}:end_sample={end*524},asetpts=PTS-STARTPTS[a{j}]');idx.append(dict(run=run,source_regular_frame_index_start=start,source_regular_frame_index_end_exclusive=end,seconds_start=offset*524/31469,seconds_end=(offset+end-start)*524/31469,label=label));offset+=end-start
 filters.append(''.join(f'[v{j}][a{j}]' for j in range(len(segments)))+f'concat=n={len(segments)}:v=1:a=1[v][a]');out=O/(name+'.mkv');cmd+=['-filter_complex',';'.join(filters),'-map','[v]','-map','[a]','-c:v','ffv1','-threads','1','-pix_fmt','bgr0','-c:a','flac',str(out)];subprocess.run(cmd,check=True);(O/(name+'.index.json')).write_text(json.dumps(idx,indent=2));print(name,offset,offset*524/31469,flush=True)
montage('three-strong-personalities',[(x+'-v3-97',0,1199,x) for x in ('expert','speedrunner','score-hunter')]);montage('matched-B-HUD-DEATH',[(x,0,1199,x) for x in ('matched-B-97','expert-v3-97','matched-DEATH-97')]);montage('death-sound-comparison',[(x,f-62,f+60,f'{x}: death event {f}') for f in (565,737) for x in ('expert-v3-97','matched-DEATH-97')]);
# Local menu comparison and an actual natural Game Over / restart (no state forcing).
a=list(map(json.loads,gzip.open(R/'speedrunner-v3-97'/'trace.jsonl.gz','rt')));restart=next(x['frame'] for x in a if 'restart' in x['events']);montage('HUD-menu-gameover-restart',[('matched-B-97',0,100,'B cold READY'),('expert-v3-97',0,100,'HUD cold READY'),('speedrunner-v3-97',restart-160,restart+140,'Natural Game Over / restart')]);montage('agent-door-stagnation-control',[('expert-97',270,600,'v2 agent stagnation at open door; not a game bug'),('expert-v3-97',230,360,'v3 corrected external control')]);montage('best-expert-score-180',[('expert-v3-37',0,1499,'Highest observed supplemental score 180')]);montage('high-risk-speedrunner',[('speedrunner-v3-37',0,1499,'Five deaths, one exit; high-risk agent')]);
