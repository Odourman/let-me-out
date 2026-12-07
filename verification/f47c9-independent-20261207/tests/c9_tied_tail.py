#!/usr/bin/env python3
"""Independent two-frame real-controller replays of developer stimulus, C9 frozen hash."""
import importlib.util,json,pathlib,collections
R=pathlib.Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('timing', R/'tests/independent_timing_closure.py');t=importlib.util.module_from_spec(spec);spec.loader.exec_module(t)
cases=json.loads((R/'fixtures/corpus-c9-drop-suffix.json').read_text())
assert len(cases)==120
all_=t.run(cases,R/'results/c9-drop-suffix-independent.json')
passed=[x for x in all_ if x['status']=='PASS'];assert len(passed)==120,(len(passed),len(all_))
low=[]
for x in passed:
 for y in x['observed']:
  low.append((y['tail']['remaining_to_258'],y['over']['remaining_to_258'],x['id'],y['step'],y['scanlines'],y['after'][0xaf-0x80],y['after'][0xa4-0x80]))
ties=[x for x in low if x[0]==9]
assert len(ties)==10,(len(ties),sorted(low)[:15])
assert all(x[4]==262 for x in low)
print('INDEPENDENT_120x2_REPLAY_PASS',json.dumps({'cases':len(passed),'frames':len(low),'min_tail':min(x[0] for x in low),'min_over':min(x[1] for x in low),'ties':ties},indent=2))
