#!/usr/bin/env python3
"""Natural INTIM 18/16/15 at real F464 pre-stage CMP, no A/PC or timer writes.
Only 120-byte input fixture is synthetic. Actual INTIM and branch are emulator-run.
"""
import sys,time,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import independent_timing_closure as t
source=json.loads((t.ROOT/'tests/cache_stage_cases.json').read_text())
labels=['plausible-1-10650','heldout-2-672','pending-neighbor-2175']
results=[]
for want in labels:
 case=next(x for x in source if x['id']==want)
 with t.Session([str(t.G),'HEADLESS',str(t.ROM)],'natural-intim-'+want,session_limit=120) as s:
  s.receive(time.monotonic()+15)
  for _ in range(24):s.command('STEP FRAME')
  s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE')
  t.stop(s,'Frame',t.VS,[0,3]);t.inject(s,case['initial']);t.pads(s,case['inputs'][0])
  s.command('CLEAR BREAKS');s.command('BREAK PC 0xfdf6');s.command('RUN');s.command('CLEAR BREAKS')
  before=t.tv(s);cpu=s.command('CPU').decode().strip();riot=s.command('RIOT TIMER').decode().strip()
  import re
  a=int(re.search(r'A=([0-9a-f]{2})',cpu).group(1),16)
  assert a in (18,16,15),(want,cpu)
  s.command('STEP INSTRUCTION');step1=s.command('CPU').decode().strip()
  s.command('STEP INSTRUCTION');step2=s.command('CPU').decode().strip()
  branch_pc=int(re.search(r'PC=([0-9a-f]{4})',step2).group(1),16)
  expect=0xfdae if a>=16 else 0xfdfa
  status='PASS' if branch_pc==expect else 'BRANCH_MISMATCH'
  result={'name':want,'intim_at_cmp':a,'tv':before,'pre_cpu':cpu,'riot':riot,'post_cmp':step1,'post_branch':step2,'branch_pc':hex(branch_pc),'expected_pc':hex(expect),'status':status}
  results.append(result);print(result,flush=True)
assert all(x['status']=='PASS' for x in results)
(t.ROOT/'results/c9-intim16-real.json').write_text(json.dumps(results,indent=2))
