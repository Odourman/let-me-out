import os,sys,json,zipfile,hashlib,subprocess,base64,io
from pathlib import Path
root=Path(os.environ['RUNNER_TEMP'])/'health-evidence';root.mkdir(exist_ok=True)
repo='Odourman/let-me-out'
def api(p):return json.loads(subprocess.check_output(['gh','api',p]))
runs=[46963774446,46964232913,46931244084,46932523760];arts=[];summary={'runs':runs,'artifacts':[],'own_stress':[],'developer_stress':[],'developer_natural':[]}
def rows(p):
 for l in p.open(errors='replace'):
  if l.startswith('{'):
   try:yield json.loads(l)
   except ValueError:pass
for run in runs:
 for a in api(f'repos/{repo}/actions/runs/{run}/artifacts')['artifacts']:
  dest=root/str(run)/a['name'];dest.mkdir(parents=True,exist_ok=True)
  zp=dest.with_suffix('.zip')
  with zp.open('wb') as f:subprocess.run(['gh','api',f'repos/{repo}/actions/artifacts/{a["id"]}/zip'],stdout=f,check=True)
  data=zp.read_bytes();sha=hashlib.sha256(data).hexdigest();assert a['digest']=='sha256:'+sha
  with zipfile.ZipFile(io.BytesIO(data)) as z:
   assert z.testzip() is None
   for n in z.namelist():assert '..' not in Path(n).parts and not n.startswith('/')
   z.extractall(dest)
  a2={'run':run,'id':a['id'],'name':a['name'],'size':len(data),'sha256':sha};summary['artifacts'].append(a2);arts.append((a2,dest))
  for p in list(dest.rglob('*.jsonl'))+list(dest.rglob('*.log')):
   for x in rows(p):
    ev=x.get('event')
    if ev=='stress_summary':
     assert x['completed']==10000 and x['hist']=={'262':9977} and x['bad']==[]
     summary['own_stress' if run==46963774446 else 'developer_stress'].append(x|{'artifact':a['name']})
    if ev=='finish' and run==46931244084:
     assert x['scanlines']['40']==1 and x['scanlines']['262']==x['frames']-1
     summary['developer_natural'].append(x|{'artifact':a['name']})
native=next(p for a,p in arts if a['name']=='HEALTH-FINAL-D-INDEPENDENT-NATIVE')
D=(native/'build1/let-me-out.bin').read_bytes();C=(native/'C/let-me-out.bin').read_bytes();assert hashlib.sha256(D).hexdigest()=='dc5953da936719b98f941f01c24d02463a18d071d9c59ca1157dab3f09d36edd'
assert D==(native/'build2/let-me-out.bin').read_bytes();assert hashlib.sha256(C).hexdigest()=='90c1b4e55da037e12baa970628b7ef9ba9c345f4d644390003f87806845809a3'
summary['bank_changed_bytes']=[sum(x!=y for x,y in zip(C[k:k+4096],D[k:k+4096]))for k in range(0,16384,4096)]
assert summary['bank_changed_bytes']==[0,0,1050,0]
summary['events_D']=json.loads((native/'events-D/summary.json').read_text());summary['events_C']=json.loads((native/'events-C/summary.json').read_text())
summary['cpu_domains']=[json.loads(l)for l in(native/'cpu-domains.jsonl').open()]
summary['raw_case_rows']=[x for x in rows(native/'events-D.jsonl')if x.get('event')in('health_case','stack_low','followup')]
summary['own_regular_stress']=sum(x['hist']['262']for x in summary['own_stress']);summary['developer_regular_stress']=sum(x['hist']['262']for x in summary['developer_stress'])
summary['developer_natural_regular']=sum(x['scanlines']['262']for x in summary['developer_natural'])
assert len(summary['own_stress'])==4 and len(summary['developer_stress'])==10 and len(summary['developer_natural'])==6
summary['production_diff_files']=subprocess.check_output(['git','diff','--name-only','ee14c4f8ab990ed1c482752107bc20906b572ddc','HEAD'],text=True).splitlines()
assert all(x.startswith(('health-final-d-audit/','.github/workflows/health-final-d'))for x in summary['production_diff_files'])
(root/'SUMMARY.json').write_text(json.dumps(summary,indent=2))
# Exact timer test against newly rebuilt D, with ROM opcode validation of the mapped bank.
log=root/'deadline911.jsonl'
with log.open('w')as f:subprocess.run([sys.executable,'health-final-d-audit/deadline.py',str(native/'build1/let-me-out.bin')],stdout=f,stderr=subprocess.STDOUT,check=True)
summary['deadline']=[x for x in rows(log)if x.get('event')in('deadline_witness','deadline_summary')]
(root/'SUMMARY.json').write_text(json.dumps(summary,indent=2))
print('HEALTH_VERIFIED_SUMMARY_BEGIN');print(json.dumps(summary,separators=(',',':')));print('HEALTH_VERIFIED_SUMMARY_END')
# Retain a compact permanent bundle of actual native logs/build and source.
paths=[p for p in native.rglob('*')if p.is_file()and not str(p.relative_to(native)).startswith(('build2/','C/'))]
paths += [native/'C/let-me-out.bin',root/'SUMMARY.json',log]
bundle=root/'HEALTH_FINAL_D_NATIVE_EVIDENCE.zip'
with zipfile.ZipFile(bundle,'w',zipfile.ZIP_DEFLATED,compresslevel=9)as z:
 for p in paths:z.write(p,('native/'+str(p.relative_to(native)))if p.is_relative_to(native)else p.name)
 for p in Path('health-final-d-audit').glob('*.py'):z.write(p,'source/'+p.name)
assert zipfile.ZipFile(bundle).testzip()is None
data=bundle.read_bytes();print('HEALTH_BUNDLE_META',json.dumps({'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}))
print('HEALTH_BUNDLE_BASE64_BEGIN');print(base64.b64encode(data).decode());print('HEALTH_BUNDLE_BASE64_END')
