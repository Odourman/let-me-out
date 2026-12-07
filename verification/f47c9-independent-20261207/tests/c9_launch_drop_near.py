#!/usr/bin/env python3
"""Independent actual-launch + pickup two-frame neighbor paths, synthetic predecessors only."""
import importlib.util,json,pathlib,collections
R=pathlib.Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('timing', R/'tests/independent_timing_closure.py');t=importlib.util.module_from_spec(spec);spec.loader.exec_module(t)
cases=json.loads((R/'fixtures/corpus-c9-shot-drop-suffix.json').read_text());assert len(cases)==300
# 75 stratified seeds covering the complete 300-case corpus index range.
sample=[cases[i] for i in range(0,300,4)]
a=t.run(sample,R/'results/c9-launch-drop-independent.json')
assert len(a)==75 and all(x['status']=='PASS' for x in a),collections.Counter(x['status'] for x in a)
obs=[y for x in a for y in x['observed']]
assert len(obs)==150 and all(x['scanlines']==262 for x in obs)
print('INDEPENDENT_LAUNCH_DROP_PASS',json.dumps({'cases':len(a),'frames':len(obs),'min_over':min(x['over']['remaining_to_258'] for x in obs),'min_tail':min(x['tail']['remaining_to_258'] for x in obs)}))
