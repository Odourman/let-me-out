"""Observer-only Stella script; intentional RAM-injected fixture, never natural reachability."""
import argparse,hashlib,json,os,re,shutil,subprocess,time
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('stella',type=Path);p.add_argument('rom',type=Path);p.add_argument('out',type=Path);p.add_argument('variant');p.add_argument('witness');a=p.parse_args()
a.out=a.out.resolve();a.out.mkdir(parents=True,exist_ok=False);rom=a.out/'game.bin';shutil.copyfile(a.rom,rom)
fixture=json.loads(Path(__file__).with_name('new_witnesses.json').read_text())[a.witness];initial=fixture['initial'];assert hashlib.sha256(bytes(initial)).hexdigest()==fixture['sha256']
sha=hashlib.sha256(rom.read_bytes()).hexdigest();assert sha in ('c0e7e27c2ed8aacceac49d2e88a695027afb6ee0483f5e64ea76f31cfdf6a3b9','04520f9f828b85b61349143b61891821e6cf00db77612d49080914154831abfb','c8beb031182593b6fcf0d5a88f6f7b441212e92050e4f4c49531f35fa8fb2354','a9a48fd62ca828f7463dc76f2fc15039d7c215babd9c9c6c33be3bae9ffb2e9b')
inputs=fixture['inputs']
if a.variant=='neutral':inputs=inputs[:-1]+[[]]
cmd=['frame #24','joy0Fire 0','frame #1','joy0Fire 1','runToPc $f02c','print pc','print _bank','print _fCount','print _scan','print _sCycles','ram','riot']
for i in range(0,120,8):cmd+=['ram $%04x '%(128+i)+' '.join('$%02x'%x for x in initial[i:i+8])]
cmd+=['ram','riot']
for i,buttons in enumerate(inputs):
 for k in ('Up','Down','Left','Right','Fire'):cmd+=['joy0'+k+' '+('0' if k.upper() in buttons else '1')]
 cmd+=['print *$0280','print *$000c']
 if i==0:cmd+=['frame #1']
 cmd+=['frame #1','print _scanEnd','print _fCount','print _bank','ram','riot']
cmd+=['saveSnap','print #46123']
basedir=a.out/'settings';basedir.mkdir();(basedir/'autoexec.script').write_text('\n'.join(cmd)+'\n');(a.out/'commands.txt').write_text('\n'.join(cmd)+'\n')
log=a.out/'stella.log'
with log.open('wb') as f:
 proc=subprocess.Popen([str(a.stella.resolve()),'-basedir',str(basedir),'-debug','-type','F6','-format','NTSC','-lc','Joystick','-rc','Joystick','-plr.ramrandom','0','-plr.bankrandom','0','-plr.tiarandom','0',str(rom)],stdout=f,stderr=subprocess.STDOUT,env=dict(os.environ,HOME=str(basedir),XDG_CONFIG_HOME=str(basedir)),cwd=a.out)
 try:
  until=time.monotonic()+120
  while time.monotonic()<until:
   if proc.poll() is not None or re.search(r'PACH_CMD print #46123\n.*?\nPACH_END',log.read_text(errors='replace'),re.S):break
   time.sleep(.25)
 finally:
  if proc.poll() is None:proc.terminate()
  try:proc.wait(timeout=10)
  except subprocess.TimeoutExpired:proc.kill();proc.wait()
text=log.read_text(errors='replace').replace('\x7f','');pairs=re.findall(r'PACH_CMD ([^\n]*)\n(.*?)\nPACH_END',text,re.S)
assert pairs and pairs[-1][0]=='print #46123','script incomplete'
def vals(k):
 out=[]
 for c,v in pairs:
  if c==k:
   m=re.search(r'#(-?\d+)',v);assert m,(c,v);out.append(int(m[1]))
 return out
dumps=[]
for c,v in pairs:
 if c=='ram':
  b=[]
  for l in v.splitlines():
   if re.match(r'^[89a-f]0:',l):b.extend(int(x,16) for x in re.findall(r'\b[0-9a-f]{2}\b',l[3:]))
  assert len(b)==128,(len(b),v)
  dumps.append(b)
assert len(dumps)==2+len(inputs),len(dumps)
pc=vals('print pc')[0];banks=vals('print _bank');frames=vals('print _fCount');scans=vals('print _scanEnd');pins=list(zip(vals('print *$0280'),vals('print *$000c')))
for buttons,(sw,fire) in zip(inputs,pins):
 expected=0xf0
 for k,bit in [('UP',16),('DOWN',32),('LEFT',64),('RIGHT',128)]:
  if k in buttons:expected &= ~bit
 assert sw&0xf0==expected and bool(fire&128)==('FIRE' not in buttons),(buttons,sw,fire)
assert pc==0xf02c and dumps[1][:120]==initial
d=dict(sha=sha,witness=a.witness,variant=a.variant,initial_match=True,pins=pins,frames=frames,banks=banks,scans=scans,posts=dumps[2:],riots=[v for c,v in pairs if c=='riot'])
(a.out/'summary.json').write_text(json.dumps(d,indent=2));print(json.dumps(d))
assert frames[1:]==list(range(frames[0]+2,frames[0]+2+len(inputs))),frames

if a.variant=='exact':
 expected=fixture['post'];actual=dumps[-1][:120]
 diff={hex(i+128):[expected[i],actual[i]] for i in range(120) if expected[i]!=actual[i]}
 public=[*range(9),16,*range(17,21),*range(22,26),*range(27,31),*range(32,36),38,*range(41,52),58,95,118]
 d['diff_all']=diff;d['public_diff']={k:v for k,v in diff.items() if int(k,16)-128 in public}
 (a.out/'summary.json').write_text(json.dumps(d,indent=2));print(json.dumps(d));assert not d['public_diff'],d
assert scans==([263] if sha=='04520f9f828b85b61349143b61891821e6cf00db77612d49080914154831abfb' and a.variant=='exact' else [262]),d
