"""Canonical D build. Diagnostic helper only; game sources are not edited."""
import argparse,hashlib,pathlib,subprocess,sys
p=argparse.ArgumentParser();p.add_argument('repository',type=pathlib.Path);p.add_argument('dasm',type=pathlib.Path);p.add_argument('output',type=pathlib.Path);a=p.parse_args()
expected='c0e7e27c2ed8aacceac49d2e88a695027afb6ee0483f5e64ea76f31cfdf6a3b9'
flags='--polish --new-gait --aggression 5 --fast-box --animation-polish --curve-audio --music-v4 --fair-key --dual-priority --fast-touch --event-priority --d3-planner --f-edge --f-horizontal --f-ai --f-four --f-miss --f-tail --f-yellow --f43 --f43-ddr --f44 2 --f45 --f46 1 --f461 --f462 --f463 --f464 --f465 --f466 3'.split()
out=a.output.resolve();out.mkdir(parents=True,exist_ok=False)
subprocess.run([sys.executable,'build_finish.py',*flags,'--dasm',str(a.dasm.resolve()),'--out',str(out)],cwd=a.repository.resolve()/'rom/fullgame',check=True)
assert hashlib.sha256((out/'let-me-out.bin').read_bytes()).hexdigest()==expected
manifest=''.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.relative_to(out).as_posix()+'\n' for f in sorted(out.rglob('*')) if f.is_file() and f.name!='SHA256SUMS')
(out/'SHA256SUMS').write_text(manifest)
print('EXACT_D_PASS',expected,'PORTABLE_MANIFEST',len(manifest.splitlines()))
