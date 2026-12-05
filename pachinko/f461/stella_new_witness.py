"""Replay original physical-controller transitions in frame-stepped Stella debugger.
The only emulator source patch logs the already-returned script command results.
No CPU/game RAM writes, no cartridge patch; startup/phase differences are not hidden.
"""
import argparse,hashlib,json,os,re,shutil,subprocess,time
from pathlib import Path
from collections import Counter
p=argparse.ArgumentParser();p.add_argument('stella',type=Path);p.add_argument('rom',type=Path);p.add_argument('inputs',type=Path);p.add_argument('out',type=Path);a=p.parse_args()
a.out=a.out.resolve();a.out.mkdir(parents=True,exist_ok=False)
rom=a.out/'game.bin';shutil.copyfile(a.rom,rom)
raw=a.inputs.read_bytes();rows=[json.loads(l) for l in raw.splitlines()];(a.out/'inputs.jsonl').write_bytes(raw)
commands=['print _fCount','print _scanEnd'];held=set()
for k in ('Up','Down','Left','Right','Fire'):commands.append('joy0'+k+' 1')
for row in rows:
    desired=set(row['buttons'])
    for k in sorted(held-desired):commands.append('joy0'+k.title()+' 1')
    for k in sorted(desired-held):commands.append('joy0'+k.title()+' 0')
    held=desired
    commands+=['frame #1','print _scanEnd','print _fCount','print _bank','print *$0280','print *$000c']
commands+=['ram','riot','saveSnap','print #46123']
script=a.out/'game.script';script.write_text('\n'.join(commands)+'\n')
basedir=a.out/'settings';basedir.mkdir()
# Debugger::autoExec loads baseDir/autoexec.script, not ROM-adjacent game.script.
(basedir/'autoexec.script').write_bytes(script.read_bytes())
log=a.out/'stella.log'
with log.open('wb') as f:
    env=dict(os.environ,HOME=str(basedir),XDG_CONFIG_HOME=str(basedir))
    proc=subprocess.Popen([str(a.stella.resolve()),'-basedir',str(basedir),'-debug','-type','F6','-format','NTSC','-lc','Joystick','-rc','Joystick','-plr.ramrandom','0','-plr.bankrandom','0','-plr.tiarandom','0',str(rom)],stdout=f,stderr=subprocess.STDOUT,env=env,cwd=a.out)
    try:
        until=time.monotonic()+240
        while time.monotonic()<until:
            if proc.poll() is not None:break
            if re.search(r'PACH_CMD print #46123\n.*?\nPACH_END',log.read_text(errors='replace'),re.S):break
            time.sleep(.5)
    finally:
        if proc.poll() is None:proc.terminate()
        try:proc.wait(timeout=10)
        except subprocess.TimeoutExpired:proc.kill();proc.wait()
text=log.read_text(errors='replace')
pairs=re.findall(r'PACH_CMD ([^\n]*)\n(.*?)\nPACH_END',text,re.S)
assert pairs and pairs[-1][0]=='print #46123','script did not execute completely'
def vals(k):
    out=[]
    for cmd,v in pairs:
        if cmd==k:
            m=re.search(r'#(-?\d+)',v)
            assert m,(cmd,v)
            out.append(int(m.group(1)))
    return out
scans=vals('print _scanEnd');frames=vals('print _fCount');banks=vals('print _bank');swcha=vals('print *$0280');fire=vals('print *$000c')
assert len(scans)==len(frames)==len(rows)+1 and len(banks)==len(swcha)==len(fire)==len(rows)
# The first scan is pre-input; record cold-start separately, don't assume Gopher alignment.
assert all(b==c+1 for c,b in zip(frames,frames[1:])),frames[:40]
mismatch=[]
for i,(row,sw,fp) in enumerate(zip(rows,swcha,fire),1):
    # Bits 7/6/5/4 are right/left/down/up; INPT4 bit 7 active low.
    expected=0xf0
    for k,b in {'RIGHT':128,'LEFT':64,'DOWN':32,'UP':16}.items():
        if k in row['buttons']:expected&=~b
    if sw&0xf0!=expected or bool(fp&128)==('FIRE' in row['buttons']):mismatch.append(i)
bad=[(i,t) for i,t in enumerate(scans[1:],1) if i>24 and t!=262]
d=dict(rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),input_sha256=hashlib.sha256(raw).hexdigest(),steps=len(rows),start_frame=frames[0],hist=dict(Counter(scans[1:])),bad=bad,input_register_mismatches=mismatch,banks=dict(Counter(banks)),instrumentation='Stella script output logging only, active-low controller pins, exact per-frame saved buttons; no RAM writes; startup differences allowed')
(a.out/'summary.json').write_text(json.dumps(d,indent=2));print(json.dumps(d))
assert not mismatch,'controller register mismatch: replay not qualified'
