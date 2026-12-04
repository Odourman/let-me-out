"""Diagnostic pilot, stock Gopher. No POKE, no ROM changes."""
import argparse, hashlib, json, random, sys
from pathlib import Path
from collections import Counter
from time import monotonic
from capture import Session, BIN, record
from replay import peek
from prove_progression import walkable, aim_for, choose_move, DIRECTIONS
from map_bank import load_maps
from build import ROOT, HERE

p=argparse.ArgumentParser()
p.add_argument('rom',type=Path);p.add_argument('out',type=Path)
p.add_argument('--seed',type=int,required=True)
p.add_argument('--policy',choices=['blind','panic','guided','aggressive','survivor'],required=True)
p.add_argument('--active',type=int,default=1500)
a=p.parse_args();a.out=a.out.resolve();a.out.mkdir(parents=True,exist_ok=False)
rng=random.Random(a.seed);maps=list(load_maps(ROOT,HERE).values())
sha=hashlib.sha256(a.rom.read_bytes()).hexdigest()
population='BLIND_CONTROLLER_ONLY' if a.policy in ('blind','panic') else 'RAM_INFORMED_CONTROLLER_ONLY'
record('identity',sha256=sha,seed=a.seed,policy=a.policy,population=population)
def active(r):return r[0x29]<128 and r[0x2c]>0 and r[0x33]==0
def anomalies(old,new,lines):
    found=[]
    if lines!=262:found.append('RASTER')
    if active(old) and (new[0x2e]>=4 or new[0x24]!=0):found.append('NPC_INVARIANT')
    return found
# Pure checker controls, not emulated evidence.
z=[0]*59;z[0x2c]=3
assert anomalies(z,z,262)==[]
assert anomalies(z,z,263)==['RASTER']
q=z.copy();q[0x24]=255
assert anomalies(z,q,262)==['NPC_INVARIANT']
record('checker_controls',positive=True,negative=True,kind='SYNTHETIC')
dirs=[(),('LEFT',),('RIGHT',),('UP',),('DOWN',),('LEFT','UP'),('LEFT','DOWN'),('RIGHT','UP'),('RIGHT','DOWN')]
hist=Counter();states=set();rooms=set();transitions=Counter();n=0;count=0;bad=[];held=set();cmd_history=[];last=None
def input_set(s,desired):
    global held
    for b in sorted(held-desired):s.command('STICK LEFT NO'+b)
    for b in sorted(desired-held):s.command('STICK LEFT '+b)
    held=set(desired)
def policy(r,i):
    if a.policy=='blind':
        return set(rng.choice(dirs))|({'FIRE'} if rng.random()<.30 else set())
    if a.policy=='panic':
        return set(rng.choice(dirs))|({'FIRE'} if i%2==0 or i%97<40 else set())
    if not active(r):return {'FIRE'} if i%2==0 else set()
    room=r[0x3a];pos=tuple(r[:2]);rows=maps[room]
    actors=[(r[0x11+j],r[0x16+j],r[0x20+j]) for j in range(4)]
    live=[q for q in actors if q[2]==255]
    def distance(x,y):return abs(x[0]-y[0])+abs(x[1]-y[1])
    legal=[(d,(pos[0]+dx,pos[1]+dy)) for d,(dx,dy) in DIRECTIONS.items() if walkable(rows,(pos[0]+dx,pos[1]+dy))]
    if a.policy=='survivor':
        return {max(legal,key=lambda q:min((distance(q[1],x) for x in live),default=1000))[0]} if legal else set()
    key=r[0x2f]&127
    if a.policy=='aggressive' and live:
        target=min(live,key=lambda q:distance(pos,q))
        aim=aim_for(rows,pos,target)
        if aim and not r[4]:return {aim,'FIRE'}
        return {min(legal,key=lambda q:distance(q[1],target))[0]} if legal else set(rng.choice(dirs))
    if key==0 and r[0x2e]<4 and actors[r[0x2e]][2]==255:
        target=actors[r[0x2e]];aim=aim_for(rows,pos,target)
        if aim and not r[4]:return {aim,'FIRE'}
        goal=lambda q:aim_for(rows,q,target) is not None
    elif key==1:
        target=(r[0x30],r[0x31]);goal=lambda q:abs(q[0]-target[0])<=6 and abs(q[1]-target[1])<=7
    elif key==2:
        y=159 if room&1 else 8
        if 64<=pos[0]<=88 and pos[1]==y:return {'DOWN' if room&1 else 'UP'}
        goal=lambda q:64<=q[0]<=88 and q[1]==y
    else:return set()
    avoid=[q[:2] for q in live]
    _,trail=choose_move(rows,pos,goal,avoid)
    if not trail:_,trail=choose_move(rows,pos,goal,[])
    return {trail[0]} if trail else set(rng.choice(dirs))
# Record exact input every step independently of observer output.
with (a.out/'inputs.jsonl').open('w') as inp, (a.out/'states.jsonl').open('w') as trace:
    with Session([str(BIN),'HEADLESS',str(a.rom.resolve())],'pachinko',session_limit=900) as s:
        s.receive(monotonic()+30)
        revision=s.command('VERSION REVISION').decode();mapper=s.command('CARTRIDGE MAPPER').decode()
        assert 'v0.57.2' in revision and mapper.strip()=='F6',(revision,mapper)
        old=peek(s,range(0x80,0xbb));desired=set()
        for i in range(a.active*4+240):
            if i<24:desired=set()
            elif i==24:desired={'FIRE'}
            elif i==25:desired=set()
            elif a.policy in ('blind','panic'):
                # Blind policy does not use observer state.
                if i%120==0:desired={'FIRE'}
                elif a.policy=='panic' or i%9==0:desired=policy(None,i)
            else:
                if i%4==0 or not active(old):desired=policy(old,i)
            input_set(s,desired)
            inp.write(json.dumps({'index':i+1,'buttons':sorted(desired)})+'\n')
            s.command('STEP FRAME');n+=1
            lines=int(s.command('TV FRAME').decode().split('total: ')[1]);new=peek(s,range(0x80,0xbb))
            is_active=active(old);count+=is_active
            hist[lines]+=1
            if is_active:
                rooms.add(old[0x3a])
                states.add(tuple([old[0],old[1],old[0x3a],old[4],old[0x2f]&127,*old[0x11:0x15],*old[0x16:0x1a],*old[0x20:0x24]]))
                transitions['life_loss']+=max(0,old[0x2c]-new[0x2c])
                transitions['exit_pending']+=int(old[0x33]!=1 and new[0x33]==1)
                transitions['shot_launch']+=int(old[4]==0 and new[4]!=0)
            row={'index':n,'active':is_active,'scanlines':lines,'before':old,'after':new,'buttons':sorted(desired)}
            trace.write(json.dumps(row,separators=(',',':'))+'\n')
            if i>=24:
                fail=anomalies(old,new,lines)
                if fail:
                    bad.append(dict(row,flags=fail));inp.flush();trace.flush()
                    s.command('SCREENSHOT '+str(a.out/'first-fault.png'))
                    for c in ('CPU','RIOT TIMER','TV','CARTRIDGE MAPPER'):
                        record('fault_debug',command=c,result=s.command(c).decode())
                    break
            old=new
            if count>=a.active:break
summary=dict(frames=n,active=count,target=a.active,hist=dict(hist),rooms=sorted(rooms),unique_projected_states=len(states),transitions=dict(transitions),bad=bad,population=population,policy=a.policy,seed=a.seed,sha256=sha)
(a.out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
record('pachinko_summary',**summary)
if bad:sys.exit(2)
if count<a.active:sys.exit(3)
