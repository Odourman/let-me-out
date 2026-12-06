#!/usr/bin/env python3
"""Read-only carrier/form state after actual console reset, cold and hot reinitialization.
Reports distribution without inferring perfect uniformity from small finite sample.
"""
import sys,re,json,time,collections,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'src/tree/rom/fullgame'))
import capture
capture.record=lambda *a,**k:None
from capture import Session
ROM=(Path(__file__).resolve().parents[1]/'rom/let-me-out.bin');G=R/'evidence/qualify/gopher-stock'
def peek(s,adrs):
 return [int(re.search(rb'= 0x([0-9a-f]+)',s.command('PEEK 0x%04x'%x))[1],16) for x in adrs]
def frame(s):
 s.command('STEP FRAME');r=int(s.command('TV FRAME').decode().split('total: ')[-1]);assert r==262,r
results=[]
with Session([str(G),'HEADLESS',str(ROM)],'independent-random-forms',session_limit=240) as s:
 s.receive(time.monotonic()+15)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');frame(s);s.command('STICK LEFT NOFIRE');frame(s)
 for j in range(32):
  # Different non-destructive frontend timing before the physical reset.
  for _ in range((j*7)%27+1):frame(s)
  s.command('PANEL HOLD RESET');frame(s);s.command('PANEL RELEASE RESET');frame(s)
  current=peek(s,[0x9b,0x9c,0x9d,0x9e,0xae,0xba,0xa0,0xa1,0xa2,0xa3,0xa4])
  forms=[(v>>2)&3 for v in current[:4]];carrier=current[4]
  assert all(f in range(4) for f in forms) and carrier in range(4),(j,current)
  assert current[6:10]==[255,255,255,255] and current[10]==0,(j,current)
  # Keep first reset ID, then test no changes to form while NPC moves.
  for _ in range(5):frame(s)
  stable=peek(s,[0x9b,0x9c,0x9d,0x9e])
  assert [(v>>2)&3 for v in stable]==forms,(j,forms,stable)
  results.append({'index':j,'carrier':carrier,'forms':forms,'room':current[5]})
  print('RESET',j,'carrier',carrier,'forms',forms,flush=True)
summary={'rom_sha256':hashlib.sha256(ROM.read_bytes()).hexdigest(),'console_resets':len(results),'carriers':dict(collections.Counter(x['carrier'] for x in results)),'form_counts':dict(collections.Counter(y for x in results for y in x['forms'])),'all_actor_count_four':True,'stable_during_5_frames':True,'rows':results}
(R/'results/random-forms.json').write_text(json.dumps(summary,indent=2));print('SUMMARY',json.dumps({k:v for k,v in summary.items() if k!='rows'}))
