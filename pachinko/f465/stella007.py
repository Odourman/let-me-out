"""Observer-only Stella script; intentional RAM-injected fixture, never natural reachability."""
import argparse,hashlib,json,os,re,shutil,subprocess,time
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('stella',type=Path);p.add_argument('rom',type=Path);p.add_argument('out',type=Path);p.add_argument('variant');a=p.parse_args()
a.out=a.out.resolve();a.out.mkdir(parents=True,exist_ok=False);rom=a.out/'game.bin';shutil.copyfile(a.rom,rom)
fixture=json.loads(Path(__file__).with_name('fixture007.json').read_text());initial=fixture['before_frame_80_f7'];sha=hashlib.sha256(rom.read_bytes()).hexdigest();assert sha in ('04520f9f828b85b61349143b61891821e6cf00db77612d49080914154831abfb','c8beb031182593b6fcf0d5a88f6f7b441212e92050e4f4c49531f35fa8fb2354',fixture['rom'],'df1ff4137367feed9d83ac02d6e424190db39fd19790b7b66f7190407c2454e2','a9a48fd62ca828f7463dc76f2fc15039d7c215babd9c9c6c33be3bae9ffb2e9b')
cmd=['frame #24','joy0Fire 0','frame #1','joy0Fire 1','runToPc $f02c','print pc','print _bank','print _fCount','print _scan','print _sCycles','ram','riot']
for i in range(0,120,8):cmd+=['ram $%04x '%(128+i)+' '.join('$%02x'%x for x in initial[i:i+8])]
cmd+=['ram','riot']
for k in ('Up','Down','Left','Right','Fire'):cmd+=['joy0'+k+' '+('0' if a.variant=='exact' and k in ('Down','Right','Fire') else '1')]
cmd+=['print *$0280','print *$000c']
for _ in range(2):cmd+=['frame #1','print _scanEnd','print _fCount','print _bank','ram','riot']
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
assert len(dumps)==4
pc=vals('print pc')[0];banks=vals('print _bank');frames=vals('print _fCount');scans=vals('print _scanEnd');sw=vals('print *$0280')[0];fire=vals('print *$000c')[0]
expected=[4,8,10,1,1,13,18,10,1,181,248,255,7,61,0,14,4,12,11,7,7,15,8,35,51,61,0,0,4,8,158,0,255,255,255,255,0,3,4,2,1,11,0,0,3,213,3,0,49,8,0,0,0,33,49,59,255,0,0,0,0,0,0,0,0,3,239,125,22,181,170,238,0,246,247,248,248,0,0,0,14,14,14,134,0,0,0,22,248,0,249,69,4,6,1,90,0,0,0,0,4,224,240,48,0,0,224,160,4,3,181,1,1,1,1,0,255,255,0,6,80]
fields=[*range(0,9),0x10,*range(0x11,0x24),0x26,0x29,0x2a,0x2b,0x2c,0x2d,0x2e,0x2f,0x30,0x31,0x32,0x33,0x3a]
d=dict(sha=sha,variant=a.variant,kind='synthetic RAM injection',pc=pc,banks=banks,frames=frames,scans=scans,initial_match=dumps[1][:120]==initial,initial_stack=dumps[1][120:],pins=[sw,fire],post=dumps[-1],post_diff_gopher_public={hex(i+128):[expected[i],dumps[-1][i]] for i in fields if expected[i]!=dumps[-1][i]},riots=[v for c,v in pairs if c=='riot'])
(a.out/'summary.json').write_text(json.dumps(d,indent=2));print(json.dumps(d))
assert pc==0xf02c and banks[0] in (0,3) and d['initial_match'],d
assert sw&0xf0==(0x50 if a.variant=='exact' else 0xf0) and bool(fire&128)==(a.variant!='exact'),d
assert frames[1:]==[frames[0]+1,frames[0]+2],d

if sha in ('c8beb031182593b6fcf0d5a88f6f7b441212e92050e4f4c49531f35fa8fb2354','a9a48fd62ca828f7463dc76f2fc15039d7c215babd9c9c6c33be3bae9ffb2e9b'):assert scans==[262,262] and (a.variant!='exact' or not d['post_diff_gopher_public']),d

if sha=='04520f9f828b85b61349143b61891821e6cf00db77612d49080914154831abfb': assert scans==[262,262] and (a.variant!='exact' or not d.get('post_diff_gopher_public',{})),d
