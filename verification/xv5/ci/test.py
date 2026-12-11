#!/usr/bin/env python3
"""Independent exact C9 two-frame +9 FrameTail physical reentry under stock Stella GUI.
Genuine Stella 6.7.1/7.0 binary, controlled RAM predecessor, no intermediate writes.
"""
from pathlib import Path
import subprocess,os,json,re,hashlib,time
R=Path.cwd()
KIT=Path('kit').resolve(); STELLA7=KIT/'bin/stella';ROM=R/'rom/let-me-out.bin'
assert hashlib.sha256(ROM.read_bytes()).hexdigest()=='afbcb864e7a0dcb017cc60d9c3fbb008687666d60134a9d7d0c76e82b3469149'
assert hashlib.sha256(STELLA7.read_bytes()).hexdigest()=='e1f89b28a26528214f4288498811e1356459ad55498e1e0e00925e876515cee0'
DATA=json.loads((R/'fixtures/corpus-c9-drop-suffix.json').read_text());CASES=[]
for phase in ('phase0-0','phase24-0'):
 CASES.append(next(c for c in DATA if c['id'].startswith('suffix-2') and phase in c['id']))
OUT=R/'results/stella-reentry';OUT.mkdir(exist_ok=True)
SH='''set -eu
export SDL_AUDIODRIVER=dummy
"$STELLA" -basedir "$SETTINGS" -debug -type F6 -format NTSC -lc Joystick -rc Joystick -plr.ramrandom 0 -plr.bankrandom 0 -plr.tiarandom 0 "$ROM" > "$OUT/stella.stdout" 2>&1 & pid=$!
trap 'kill "$pid" 2>/dev/null || true' EXIT
for i in $(seq 1 50);do if "$XDOTOOL" search --onlyvisible --name 'Debugger mode' >/dev/null 2>&1;then break;fi;sleep .1;done
sleep 0.6
while IFS= read -r cmd; do "$XDOTOOL" type --delay 1 "$cmd"; "$XDOTOOL" key Return; sleep 0.16; done < "$OUT/commands.txt"
sleep 0.45
'''
for f in CASES:
 q=f['initial'];s=q[42]+256*q[43];r=120*int(q[47]==2)-60*sum(x<128 for x in q[32:36]);r=0 if q[51]!=0 or q[41]>=128 or q[44]==0 else max(0,min(65535,s+r))-s
 val=r%1000000;q[36]=((val//10)%10)*16+val%10;q[119]=((val//1000)%10)*16+((val//100)%10);q[71]=((val//100000)%10)*16+(val//10000)%10
RES=[]
for phase,cas in zip(('phase0','phase24'),CASES):
 for version,exe in [('6.7.1',KIT/'bin/stella')]:
  p=OUT/(phase+'-stella-'+version);settings=p/'settings';settings.mkdir(parents=True,exist_ok=True)
  commands=['frame #24','joy0Fire 0','frame #1','joy0Fire 1','runToPc $f02c']
  for i in range(0,120,8):commands.append('ram $%04x '%(128+i)+' '.join('#%d'%v for v in cas['initial'][i:i+8]))
  commands+=['joy0Up 1','joy0Down 1','joy0Left 1','joy0Right 1','joy0Fire 1']
  (settings/'autoexec.script').write_text('\n'.join(commands)+'\n')
  # After first frame set LEFT+UP immediately, then finish second frame.
  cmds=['print pc','print _fCount','ram','print *$0280','frame #1','joy0Left 0','joy0Up 0','print *$0280','frame #1','print _scanEnd','print _fCount','print _bank','ram','riot','saveSes '+str(p/'session.txt')]
  (p/'commands.txt').write_text('\n'.join(cmds)+'\n')
  env=dict(os.environ,STELLA=str(exe),SETTINGS=str(settings),ROM=str(ROM),OUT=str(p),XDOTOOL=str(KIT/'bin/xdotool'),PATH=str(KIT/'bin')+':'+os.environ['PATH'],LD_LIBRARY_PATH=str(KIT/'lib')+':'+os.environ.get('LD_LIBRARY_PATH',''))
  try:
   t=time.time();proc=subprocess.run(['timeout','40','xvfb-run','-a','-s','-screen 0 1280x960x24','bash','-c',SH],env=env,capture_output=True,timeout=44)
   (p/'transport.log').write_bytes(proc.stdout+proc.stderr);d=(p/'session.txt').read_text() if (p/'session.txt').exists() else ''
   m=re.search(r'> print _scanEnd\s+.*?#(\d+)',d)
   res={'case':cas['id'],'emulator':version,'emulator_sha256':hashlib.sha256(exe.read_bytes()).hexdigest(),'scanlines_last':int(m.group(1)) if m else None,'session':bool(d),'exit':proc.returncode,'seconds':round(time.time()-t,1),'capture_tail':d[-350:]}
   print(res,flush=True);RES.append(res)
  except Exception as e: print('ERROR',phase,version,str(e),flush=True);RES.append({'case':cas['id'],'emulator':version,'error':str(e)})
(R/'results/c9-stella-reentry.json').write_text(json.dumps(RES,indent=2))
assert all(x.get('scanlines_last')==262 and x['session'] for x in RES),RES
