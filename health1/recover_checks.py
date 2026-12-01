import sys,subprocess,json,hashlib,copy
from pathlib import Path
root=Path(__file__).resolve().parents[1];cwd=root/'rom/fullgame';edge=sys.argv[1];out=Path(sys.argv[2]).resolve();rom=out/'candidate.bin';base=out/'baseline.bin'
def run(name,args):
 with (out/(name+'.log')).open('w') as f:subprocess.run([sys.executable,*map(str,args)],cwd=cwd,stdout=f,stderr=subprocess.STDOUT,check=True,timeout=650)
def rows(name,event):return [d for l in (out/(name+'.log')).open() if l.startswith('{') and (d:=json.loads(l)).get('event')==event]
run('baseline-evasive',['trace_visibility_v.py',base,out/'baseline-evasive','--style','evasive','--frames',360])
run('candidate-evasive',['trace_visibility_v.py',rom,out/'candidate-evasive','--style','evasive','--frames',360])
a=rows('baseline-evasive','visibility_summary')[0];b=rows('candidate-evasive','visibility_summary')[0]
assert not b['bad_raster'] and b['hist']=={'262':337}
if edge=='top':assert a['bad_raster']==list(range(308,324))
for name,args in [
 ('five',['probe_five_v.py',rom,out/'five',edge]),
 ('triple',['probe_unified_triple_v.py',rom,out/'triple',edge]),
 ('coverage',['probe_general_v.py',rom,out/'coverage',edge,'--per-stratum',20]),
 ('hud',['probe_arcade_v.py',rom,out/'hud']),
 ('play',['play_arcade_v.py',rom,out/'play',edge]),
 ('boot',['prove_boot.py',rom,out/'boot']),
 ('stack',['stack_replay_v.py',rom,out/'play.log']),
 ('baseline-stack',['stack_replay_v.py',base,out/'play.log']),
 ('stress',[root/'health1/recover_stress.py',rom,403 if edge=='top' else 404]),
 ('cpu',[root/'health1/recover_cpu.py',out])]:run(name,args)
r={'edge':edge,'rom_sha256':hashlib.sha256(rom.read_bytes()).hexdigest(),'baseline_raster':a['hist'],'candidate_raster':b['hist']}
for name,count,masks in [('five',60,5),('triple',168,4)]:
 rr=rows(name,'horizontal_pair')
 def valid(d):return sum(x==y for x,y in d['npc_pixels'])>=masks and d['npc_extra']==0 and d['scanlines']=={'262':1}
 assert len(rr)==count and all(valid(d) for d in rr);r[name]=count
 if name=='five':
  z=copy.deepcopy(rr);z[0]['npc_pixels'][0][0]-=1;assert sum(valid(d) for d in z)==59
c=rows('coverage','coverage');assert len(c)==240 and all(d['scanlines']=={'262':1} for d in c)
r['coverage']={'cases':len(c),'full_masks':sum(sum(x==y for x,y in d['npc_pixels']) for d in c),'extra_white':sum(d['npc_extra'] for d in c),'extra_yellow':sum(d['player_extra'] for d in c),'missing_pf':sum(d['pf_missing'] for d in c)}
h=rows('hud','score_hud');assert len(h)==7 and all(d['missing']==d['extra']==0 for d in h);r['hud']=7
p=rows('play','room_exit');assert len(p)==4 and p[-1]['score']==735 and p[-1]['lives']==4 and all(d['success'] and set(d['scanlines'])=={'262'} for d in p);r['room_exit_scores']=[d['score'] for d in p]
assert len(rows('boot','boot'))==4;r['boots']=4
r['stack']=rows('stack','stack_replay_end')[0];r['baseline_stack']=rows('baseline-stack','stack_replay_end')[0]
r['stress']=rows('stress','stress_summary')[0];assert r['stress']['bad']==([[4124,263]] if edge=='top' else [[1751,263]])
if edge=='top':
 for label,rr in [('A1',base),('A2',base),('B',rom)]:run('parity-'+label,[root/'health1/recover_parity.py',rr,out/'baseline-evasive.log',out/('parity-'+label)])
 sets=[[json.loads(l) for l in (out/('parity-'+label)/'frames.jsonl').open()] for label in ['A1','A2','B']];x,y,z=sets
 assert len(x)==len(y)==len(z)==337 and x==y
 assert all(a['state']==b['state'] for a,b in zip(x,z));changed=[a['frame'] for a,b in zip(x,z) if a['rgb_sha256']!=b['rgb_sha256']];assert changed==list(range(308,324))
 r['parity']={'AA_frames_equal':337,'AB_semantic_equal':337,'AB_changed_images':changed}
r['disposition']='HEALTH_PARTIAL / MEASURED_BOUNDED_IMPROVEMENT / LONG_STRESS_FAIL / EXPERIMENT_ONLY / NO_PROMOTION / INDEPENDENT_VERIFICATION_NOT_RUN'
(out/'SUMMARY.json').write_text(json.dumps(r,indent=2));print(json.dumps(r))
