"""Replay original physical-controller transitions in frame-stepped Stella debugger.
The only emulator source patch logs the already-returned script command results.
No CPU/game RAM writes, no cartridge patch; startup/phase differences are not hidden.
"""
import argparse,hashlib,json,os,re,shutil,subprocess,time,gzip
from pathlib import Path
from collections import Counter
p=argparse.ArgumentParser();p.add_argument('stella',type=Path);p.add_argument('rom',type=Path);p.add_argument('inputs',type=Path);p.add_argument('out',type=Path);a=p.parse_args()
a.out=a.out.resolve();a.out.mkdir(parents=True,exist_ok=False)
rom=a.out/'game.bin';shutil.copyfile(a.rom,rom)
raw=a.inputs.read_bytes();rows=[json.loads(l) for l in raw.splitlines()];(a.out/'inputs.jsonl').write_bytes(raw)
commands=['print _fCount','print _scanEnd','ram','riot'];held=set()
for k in ('Up','Down','Left','Right','Fire'):commands.append('joy0'+k+' 1')
for row in rows:
    desired=set(row['buttons'])
    for k in sorted(held-desired):commands.append('joy0'+k.title()+' 1')
    for k in sorted(desired-held):commands.append('joy0'+k.title()+' 0')
    held=desired
    commands+=['frame #1','print _scanEnd','print _fCount','print _bank','print *$0280','print *$000c','ram','riot']
commands+=['saveSnap','print #46123']
script=a.out/'game.script';script.write_text('\n'.join(commands)+'\n')
basedir=a.out/'settings';basedir.mkdir()
# Debugger::autoExec loads baseDir/autoexec.script, not ROM-adjacent game.script.
(basedir/'autoexec.script').write_bytes(script.read_bytes())
log=a.out/'stella.log'
with log.open('wb') as f:
    env=dict(os.environ,HOME=str(basedir),XDG_CONFIG_HOME=str(basedir))
    proc=subprocess.Popen([str(a.stella.resolve()),'-basedir',str(basedir),'-debug','-type','F6','-format','NTSC','-lc','Joystick','-rc','Joystick','-plr.ramrandom','0','-plr.bankrandom','0','-plr.tiarandom','0',str(rom)],stdout=f,stderr=subprocess.STDOUT,env=env,cwd=a.out)
    try:
        until=time.monotonic()+420
        while time.monotonic()<until:
            if proc.poll() is not None:break
            if re.search(r'PACH_CMD print #46123\n.*?\nPACH_END',log.read_text(errors='replace'),re.S):break
            time.sleep(1)
    finally:
        if proc.poll() is None:proc.terminate()
        try:proc.wait(timeout=10)
        except subprocess.TimeoutExpired:proc.kill();proc.wait()
text=log.read_text(errors='replace').replace('\x7f','')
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

# Compare actual full RIOT RAM dumps at each frame boundary; only 59 bytes
# were recorded by Gopher's original observer. Preserve all others separately.
dumps=[];timers=[]
for cmd,v in pairs:
    if cmd=='ram':
        b=[]
        for l in v.splitlines():
            if re.match(r'^[89a-f]0:',l):
                b.extend(int(x,16) for x in re.findall(r'\b[0-9a-f]{2}\b',l[3:]))
        assert len(b)==128,(len(b),v)
        dumps.append(b)
    if cmd=='riot':
        t=re.search(r'INTIM=([0-9a-f]{2})\s+285/TIMINT=([0-9a-f]{2})',v)
        assert t,v
        timers.append(dict(intim=int(t[1],16),timint=int(t[2],16),raw=v))
assert len(dumps)==len(timers)==len(rows)+1
g=[json.loads(l) for l in gzip.decompress(a.inputs.with_name('states.jsonl.gz').read_bytes()).splitlines()]
assert len(g)==len(rows)
# Public game state, exclude renderer scratch but include RNG and frame clock.
fields={'PX':[0],'PY':[1],'aim':[2],'pressed':[3],'shot':[4,5,6,7],'hunt':[8],'clock':[0x10],'NPC_X':list(range(0x11,0x15)),'NPC_Y':list(range(0x16,0x1a)),'NPC_dir':list(range(0x1b,0x1f)),'NPC_life':list(range(0x20,0x24)),'quota':[0x26],'mode':[0x29],'score':[0x2a,0x2b],'lives':[0x2c],'RNG':[0x2d],'carrier':[0x2e],'key':[0x2f,0x30,0x31,0x32],'event':[0x33],'room':[0x3a]}
def projection(b):return {k:[b[i] for i in v] for k,v in fields.items()}
gg=[g[0]['before']]+[x['after'] for x in g]
def compare(a,b):return {k:[v,projection(b)[k]] for k,v in projection(a).items() if v!=projection(b)[k]}
first={};first_full=None;first_active=None;both=[]
for i,(st,go) in enumerate(zip(dumps,gg)):
    dif=compare(st,go)
    if dif and first_full is None:first_full={'step':i,'fields':dif}
    if i and g[i-1]['active'] and dif and first_active is None:first_active={'step':i,'fields':dif}
    for k,v in dif.items():first.setdefault(k,dict(step=i,stella=v[0],gopher=v[1]))
    both.append(dict(step=i,stella_ram=st,gopher_ram=go,stella_timer=timers[i],stella_scanlines=scans[i],gopher_scanlines=None if not i else g[i-1]['scanlines'],differences=dif))
with gzip.open(a.out/'state-comparison.jsonl.gz','wt') as f:
    for r in both:f.write(json.dumps(r)+'\n')
offsets={}
for o in (-2,-1,0,1,2):
    vals_=[(i,compare(dumps[i],gg[i+o])) for i in range(1,len(dumps)) if 0<=i+o<len(gg)]
    offsets[str(o)]=dict(comparisons=len(vals_),equal=sum(not v for _,v in vals_),first_different=next((i for i,v in vals_ if v),None))
d.update(first_public_difference=first_full,first_active_difference=first_active,first_field_differences=first,offset_comparison=offsets,final_stella=projection(dumps[-1]),final_gopher=projection(gg[-1]),final_stella_timer=timers[-1],initial_stella=projection(dumps[0]),initial_gopher=projection(gg[0]))
(a.out/'summary.json').write_text(json.dumps(d,indent=2));print(json.dumps(d))
