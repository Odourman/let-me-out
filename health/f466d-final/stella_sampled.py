import json,os,subprocess,sys,time,hashlib,pathlib,re,concurrent.futures
P=pathlib.Path(__file__).resolve().parent
rom=pathlib.Path(os.environ['DROM']); neg=P/'B.bin'; kit=pathlib.Path('/usr');out=P/'stella-sampled';out.mkdir(exist_ok=True)
natural=json.load(open(P/'natural.json')); w=json.load(open(P/'w.json'))
fixtures=[(f['id'],f,rom,False) for f in natural]+[(f['id']+'-neutral',f,rom,True) for f in natural]+[('W012-D',w,rom,False),('W012-B',w,neg,False),('W012-B-neutral',w,neg,True)]
if len(sys.argv)>1:fixtures=[x for x in fixtures if x[0] in sys.argv[1:]]
def run(q):
 name,f,rom,neutral=q; d=out/name;d.mkdir(exist_ok=False); settings=d/'settings';settings.mkdir(); initial=f['initial'];b=[] if neutral else f['inputs'][0]
 cmd=['frame #24','joy0Fire 0','frame #1','joy0Fire 1','runToPc $f02c']
 for i in range(0,120,8):cmd+=['ram $%04x '%(128+i)+' '.join('#%d'%x for x in initial[i:i+8])]
 for k in ('Up','Down','Left','Right','Fire'):cmd+=['joy0'+k+' '+('0' if k.upper() in b else '1')]
 (settings/'autoexec.script').write_text('\n'.join(cmd)+'\n'); (d/'fixture.json').write_text(json.dumps(dict(id=name,initial=initial,buttons=b,sha256=hashlib.sha256(rom.read_bytes()).hexdigest())))
 # Commands typed into stock debugger console; autoexec results are not logged.
 commands=['print pc','print _bank','print _fCount','ram','print *$0280','print *$000c','frame #1','stepWhile {(pc!=$f152)||(_bank!=#2)}','print pc','print _bank','print *$0280','print *$000c','frame #1','print _scanEnd','print _fCount','print _bank','ram','riot','saveSes '+str(d/'session.txt')]
 (d/'commands.json').write_text(json.dumps(commands));
 shell='''set -eu
export SDL_AUDIODRIVER=dummy
export PATH="/tmp/stella-source:$KIT/bin:$PATH"
stella -basedir "$SETTINGS" -debug -type F6 -format NTSC -lc Joystick -rc Joystick -plr.ramrandom 0 -plr.bankrandom 0 -plr.tiarandom 0 "$ROM" >"$OUT/stella.log" 2>&1 & p=$!
trap 'kill $p 2>/dev/null || true' EXIT
for i in $(seq 1 50); do if xdotool search --onlyvisible --name 'Debugger mode' >/dev/null 2>&1; then break; fi; sleep .1; done
sleep .5
while IFS= read -r cmd; do xdotool type --delay 1 "$cmd"; xdotool key Return; sleep .30; done < "$OUT/commands.txt"
sleep .3
import -window root "$OUT/debug.png"
'''
 (d/'commands.txt').write_text('\n'.join(commands)+'\n'); env=dict(os.environ,KIT=str(kit),SETTINGS=str(settings),ROM=str(rom),OUT=str(d)); p=subprocess.run(['xvfb-run','-a','-s','-screen 0 1280x960x24','bash','-c',shell],env=env,cwd=d,capture_output=True,timeout=30); (d/'transport.log').write_bytes(p.stdout+p.stderr)
 s=(d/'session.txt').read_text(); # wrapping by Stella terminal; parse memory rows by matching bytes on each line
 print(name,p.returncode,repr(s[-200:]),flush=True)
 return name
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex: list(ex.map(run,fixtures))
