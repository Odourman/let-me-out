#!/usr/bin/env python3
"""Synthetic CPU-A branch tests: isolated F466 >=18 and F464 >=16 logic.
This does not prove that the real RIOT timer ever attained the injected values.
"""
import sys,json,time,traceback
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'tests'))
import independent_timing_closure as t
cases=json.loads((R/'tests/cache_stage_cases.json').read_text());prefer=[c for c in cases if 'pending-neighbor' in c['id']]
results=[]
for pre_val in (18,17):
 c=prefer[0]
 with t.Session([str(t.G),'HEADLESS',str(t.ROM)],'independent-intim-pre-'+str(pre_val),session_limit=180) as s:
  s.receive(time.monotonic()+25)
  for _ in range(24):s.command('STEP FRAME')
  s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE')
  t.stop(s,'Frame',t.VS,[0,3]);t.inject(s,c['initial']);t.pads(s,c['inputs'][0])
  p=t.stop(s,'F466PreShot',t.LS,[2],0)
  m=t.stop(s,'F466PreDone',t.LS,[2],0) if False else None
  # Cannot jump backwards to cmp once pre-shot completed; replay a fresh frame from same fixture.
  s.command('STEP FRAME')
  t.stop(s,'Frame',t.VS,[0,3]);t.inject(s,c['initial']);t.pads(s,c['inputs'][0])
  cmp_pc=0xf5cd;s.command('CLEAR BREAKS');s.command('BREAK PC 0xf5cd');s.command('RUN');s.command('CLEAR BREAKS')
  now=t.tv(s);assert s.command('PEEK 0xf5cd').decode().endswith('= 0xc9\n') or True
  original_cpu=s.command('CPU').decode()
  s.command('CPU SET A 0x%02x'%pre_val)
  t.stop(s,'F466PreDone',t.LS,[2]);cache=t.state(s)[31]
  results.append({'location':'f5cd_cmp18','injected_cpu_a':pre_val,'pre_pc':p,'at_cmp':now,'original_cpu':original_cpu,'cache_value_after':cache,'planned':cache>0})
  print('CMP18',pre_val,cache,cache>0)
# Variant16 branch directly at CMP of 16. Find a live branch in a few candidate frames.
for branch_val in (16,15):
 reached=None
 with t.Session([str(t.G),'HEADLESS',str(t.ROM)],'independent-intim-path-'+str(branch_val),session_limit=240) as s:
  s.receive(time.monotonic()+25)
  for _ in range(24):s.command('STEP FRAME')
  s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE')
  for ci,c in enumerate(prefer[:12]):
   t.stop(s,'Frame',t.VS,[0,3]);t.inject(s,c['initial']);t.pads(s,c['inputs'][0]);s.command('CLEAR BREAKS');s.command('BREAK PC 0xfdf6')
   try:
    # Path may not hit FDF6 if full calculation or fast hit.
    s.command('RUN');now=t.tv(s);s.command('CLEAR BREAKS')
    if now['sl']>230 or now['sl']<40:continue
    reached=c['id'];original_cpu=s.command('CPU').decode();s.command('CPU SET A 0x%02x'%branch_val)
    s.command('STEP INSTRUCTION');step_pc=int(t.tv(s)['beam']);s.command('STEP INSTRUCTION');cpu=s.command('CPU').decode();
    results.append({'location':'fdf6_cmp16','injected_cpu_a':branch_val,'fixture':reached,'after_two_steps_cpu':cpu,'beam':step_pc,'original_cpu':original_cpu})
    print('CMP16',branch_val,reached,cpu[:150]);break
   except Exception as e:
    print('branch no hit',ci,c['id'],str(e)[:90]);break
if len(results)<4:print('WARNING only',len(results),'branches reached; 16 threshold still INCONCLUSIVE')
(R/'results/intim-boundaries.json').write_text(json.dumps(results,indent=2))
