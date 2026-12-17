#!/usr/bin/env python3
"""Independent OPT2 delta evidence recomputation. Python 3 standard library only.
Run from an extracted independent evidence archive directory.
Does not execute emulator, interpret CPU flags, or assert universal gameplay proof.
"""
from pathlib import Path
import collections, hashlib, json, glob, wave
R=Path(__file__).resolve().parent
BASE='6ece4054658355fc284a2865f37f00087a9620736d1ca53464b15b6bb7027e2e'
OPT2='51e0ea51c10923f06ed0091e6c1a217fb5c3fe4fe1829eee6fd6a32a22dd65cf'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def lines(p):return [json.loads(x) for x in Path(p).read_text().splitlines() if x.strip()]
def fixture(prefix):
 return {x['id']:x for p in (R/'native').glob(prefix+'-*.jsonl') for x in lines(p)}
assert sha(R/'roms/B10-48.bin')==BASE
assert sha(R/'roms/OPT2.bin')==OPT2
control=(R/'roms/B10-48.bin').read_bytes();opt=(R/'roms/OPT2.bin').read_bytes()
assert len(control)==len(opt)==16384
bankdiff=[sum(x!=y for x,y in zip(control[4096*i:4096*(i+1)],opt[4096*i:4096*(i+1)])) for i in range(4)]
assert bankdiff==[0,0,210,0],bankdiff
base=fixture('base-build');cand=fixture('opt2-build');assert len(base)==len(cand)==154 and base.keys()==cand.keys()
for key in base:
 a,b=base[key],cand[key]
 assert a['raster']==b['raster']==262 and not a['bad'] and not b['bad']
 assert a['post']==b['post'] and a['rgb_sha']==b['rgb_sha']
 assert a['plan']==b['plan'] and a['actual']==b['actual'] and a['vis']==b['vis']
 assert not a['wait']['expired'] and not b['wait']['expired']
 assert not a['over']['expired'] and not b['over']['expired']
wait=collections.Counter(cand[k]['wait']['underflow']-base[k]['wait']['underflow'] for k in base)
over=collections.Counter(cand[k]['over']['underflow']-base[k]['over']['underflow'] for k in base)
assert wait=={0:144,76:10} and over=={0:36,2:93,4:25}
a=lines(R/'cold/base-build/raw.jsonl');b=lines(R/'cold/opt2-build/raw.jsonl')
assert len(a)==len(b)==240
assert all(x['ram']==y['ram'] and x['pins']==y['pins'] and x['raster']==y['raster'] and x['rgb_sha']==y['rgb_sha'] for x,y in zip(a,b))
raster=collections.Counter(x['raster'] for x in a);assert raster=={262:239,35:1}
assert sum(x['rgb_sha'] is not None for x in a)==15
x=lines(R/'near/B10-48-prior-independent-raw.jsonl');y=lines(R/'near/OPT2-fresh-raw.jsonl')
assert len(x)==len(y)==32
vis=collections.Counter();near=collections.Counter();n=0
for aa,bb in zip(x,y):
 for old,new in zip([aa]+aa['follow'],[bb]+bb['follow']):
  n+=1
  assert old['post']==new['post'] and old['vis']==new['vis'] and old['raster']==new['raster']==262
  for exposure in new['vis']:
   vis[exposure['classification']]+=1
   if exposure['near']:near[exposure['classification']]+=1
assert n==160 and vis=={'full':232,'absent':88} and near=={'full':72,'absent':88}
wavs=[next((R/'pcm'/v).glob('*.wav')) for v in ('base-build','opt2-build')]
assert wavs[0].read_bytes()==wavs[1].read_bytes()
with wave.open(str(wavs[0])) as f:
 audio={'samples':f.getnframes(),'rate':f.getframerate(),'channels':f.getnchannels(),'bits':8*f.getsampwidth()}
assert audio=={'samples':125274,'rate':31360,'channels':1,'bits':16}
models=[json.loads((R/'models'/f'{v}.json').read_text()) for v in ('base','opt2')]
assert all(len(z)==12 for z in models)
model={v:{'late_min':min(z['margin'] for z in rows),'early_min':min(z['early_reject_margin'] for z in rows),'early_to_late_max':max(z['early_to_late_max'] for z in rows)} for v,rows in zip(('base','opt2'),models)}
assert model=={'base':{'late_min':7,'early_min':25,'early_to_late_max':450},'opt2':{'late_min':9,'early_min':31,'early_to_late_max':444}}
stack=[json.loads((R/'models'/f'{v}-stack.json').read_text()) for v in ('base','opt2')]
assert [z['byte_matches'] for z in stack]==[8229,8221]
assert all(z['conservative_stack_max_bytes']==6 and z['minimum_allowed_sp']=='0xf9' and not z['errors'] for z in stack)
res={'ROM_SHA256':{'control':BASE,'opt2':OPT2},'bankdiff':bankdiff,'native_pairs':len(base),'native_post_RAM128_RGB_plan_movement_visibility_match':154,'native_regular_262_each':154,'wait_delta':dict(wait),'overscan_delta':dict(over),'cold_frames':len(a),'cold_full_RAM128_and_pins_match':240,'cold_raster':dict(raster),'cold_RGB_matches':15,'near_cases':len(x),'near_frames':n,'near_vis':dict(vis),'near_exposures':dict(near),'PCM':{'sha256':sha(wavs[0]),**audio},'modeled_cycle_margins':model,'instruction_bytes':[z['byte_matches'] for z in stack],'stack_max_modeled':6}
print(json.dumps(res,indent=2,sort_keys=True))
