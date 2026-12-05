"""Pachinko II: frozen ROM, natural controller-only, separately labelled observation populations."""
import argparse, csv, gzip, hashlib, json, os, random, re, subprocess, sys
from pathlib import Path
from collections import Counter
from time import monotonic
from capture import Session, BIN, record
from replay import peek
from aperture_audit import TV, native_picture
from prove_progression import walkable, aim_for, choose_move, DIRECTIONS
from map_bank import load_maps
from build import ROOT, HERE
from pixels import YELLOW, WHITE, BROWN
from PIL import Image

SHA='df1ff4137367feed9d83ac02d6e424190db39fd19790b7b66f7190407c2454e2'
PROFILES=['blind','panic','diagonal','reversal','aggressive','survivor','wall','keyroute','prolonged','restart','longplay','mixed','pixel']
p=argparse.ArgumentParser()
p.add_argument('rom',type=Path);p.add_argument('out',type=Path)
p.add_argument('--profile',choices=PROFILES,required=True);p.add_argument('--seed',type=int,required=True)
p.add_argument('--active',type=int,default=8500);p.add_argument('--video',action='store_true')
a=p.parse_args();a.out=a.out.resolve();a.out.mkdir(parents=True,exist_ok=False)
rom=a.rom.resolve();assert len(rom.read_bytes())==16384 and hashlib.sha256(rom.read_bytes()).hexdigest()==SHA
rng=random.Random(a.seed);maps=list(load_maps(ROOT,HERE).values())
dirs=[(),('LEFT',),('RIGHT',),('UP',),('DOWN',),('LEFT','UP'),('LEFT','DOWN'),('RIGHT','UP'),('RIGHT','DOWN')]
diag=dirs[5:];card=list(DIRECTIONS)
blind=a.profile in ('blind','panic','diagonal','reversal','wall','prolonged','restart')
population='PIXEL_ONLY' if a.profile=='pixel' else 'BLIND_CONTROLLER_ONLY' if blind else 'RAM_INFORMED_CONTROLLER_ONLY'
wait=24+random.Random(a.seed^0x461).randrange(120)
def active(r):return r[0x29]<128 and r[0x2c]>0 and r[0x33]==0
def score(r):return r[0x2a]+256*r[0x2b]
def dxy(p,q):return abs(p[0]-q[0])+abs(p[1]-q[1])
def check(old,new,t,i,buttons):
    errors=[]
    if (i==1 and t not in (35,262)) or (i>1 and t!=262):errors.append('RASTER')
    if active(old) and new[0x29]<128:
        if new[0x2e]>=4 or new[0x24]!=0 or new[0x3a]>=4:errors.append('NPC_OR_ROOM_INVARIANT')
        if active(new) and new[0x3a]==old[0x3a] and new[0x2c]==old[0x2c]:
            if old[4]==0 and new[4]!=0 and not (set(buttons)-{'FIRE'}):errors.append('NEUTRAL_SHOT_LAUNCH')
            if old[4] and new[4] and old[7]!=new[7]:errors.append('SHOT_DIRECTION_CHANGED')
            if score(new)>score(old):errors.append('SCORE_WITHOUT_EXIT')
    return errors
# Positive/negative oracle controls are synthetic, not emulator exposures.
z=[0]*59;z[0x2c]=3
assert check(z,z,262,2,[])==[]
assert check(z,z,263,2,[])==['RASTER']
q=z.copy();q[4]=1
assert 'NEUTRAL_SHOT_LAUNCH' in check(z,q,262,2,['FIRE'])
q=z.copy();q[0x2a]=45
assert 'SCORE_WITHOUT_EXIT' in check(z,q,262,2,[])
record('checker_controls',kind='SYNTHETIC',pass_=True)
held=set();hist=Counter();counts=Counter();rooms=Counter();bad=[];visited=set();state_hash=hashlib.sha256();input_hash=hashlib.sha256();n=0;act=0;desired=set();latest_rgb=None;last_fire=False;last_dir=None;path_cache=[];cache_key=None
ff=None;harness_error=None
if a.video:
    (a.out/'video').mkdir()
    ff=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','160x214','-r','60000/1001','-i','-','-vf','scale=640:480:flags=neighbor,setsar=1','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',str(a.out/'video/gameplay-silent.mp4')],stdin=subprocess.PIPE)
def route_policy(r,i):
    room=r[0x3a];pos=tuple(r[:2]);rows=maps[room]
    actors=[(r[0x11+j],r[0x16+j],r[0x20+j]) for j in range(4)]
    live=[q for q in actors if q[2]==255]
    legal=[(d,(pos[0]+dx,pos[1]+dy)) for d,(dx,dy) in DIRECTIONS.items() if walkable(rows,(pos[0]+dx,pos[1]+dy))]
    safety=lambda q:min((dxy(q[1],x) for x in live),default=1000)
    if a.profile=='survivor':
        return {max(legal,key=lambda q:(safety(q),rng.random()))[0]} if legal else set()
    key=r[0x2f]&127
    # Longplay does not inspect hidden carrier identity.
    if a.profile=='aggressive' and live:
        target=min(live,key=lambda q:dxy(pos,q))
        aim=aim_for(rows,pos,target)
        if aim and not r[4]:return {aim,'FIRE'}
        return {min(legal,key=lambda q:dxy(q[1],target))[0]} if legal else set(rng.choice(dirs))
    if key==0 and live:
        carrier=r[0x2e]
        target=actors[carrier] if a.profile=='keyroute' and carrier<4 and actors[carrier][2]==255 else min(live,key=lambda q:dxy(pos,q))
        aim=aim_for(rows,pos,target)
        if aim and not r[4]:return {aim,'FIRE'}
        goal=lambda q:aim_for(rows,q,target) is not None
    elif key==1:
        target=(r[0x30],r[0x31]);goal=lambda q:abs(q[0]-target[0])<=6 and abs(q[1]-target[1])<=7
    elif key==2:
        y=159 if room&1 else 8
        if 64<=pos[0]<=88 and ((room&1 and pos[1]>=y) or (not room&1 and pos[1]<=y)):return {'DOWN' if room&1 else 'UP'}
        goal=lambda q:64<=q[0]<=88 and q[1]==y
    else:return set(rng.choice(dirs))
    avoid=[q[:2] for q in live]
    # Bound pathfinding: direct greedy step most frames, BFS every 24 decisions.
    if i%24==0:
        _,trail=choose_move(rows,pos,goal,avoid)
        if not trail:_,trail=choose_move(rows,pos,goal,[])
        if trail:return {trail[0]}
    if legal:
        if key==2:target=(76,y)
        return {min(legal,key=lambda q:dxy(q[1],target)-.2*safety(q)+rng.random()*2)[0]}
    return set(rng.choice(dirs))
def pixel_policy(rgb,i):
    if rgb is None:return {'FIRE'} if i%2==0 else set()
    # Read only actual screenshot RGB; no RAM feedback to this policy.
    ys=[(j%160,j//160) for j,c in enumerate(rgb) if c==YELLOW and 23<=j//160<183]
    ws=[(j%160,j//160) for j,c in enumerate(rgb) if c==WHITE and 23<=j//160<183]
    if not ys:return {'FIRE'} if i%2==0 else set()
    x=sorted(v[0] for v in ys)[len(ys)//2];y=sorted(v[1] for v in ys)[len(ys)//2]
    opts=[]
    for d,(dx,dy) in DIRECTIONS.items():
        tx=x+6*dx;ty=y+6*dy
        if not(4<=tx<156 and 23<=ty<183):continue
        if rgb[ty*160+tx]==BROWN:continue
        dist=min((abs(tx-u)+abs(ty-v) for u,v in ws),default=100)
        opts.append((dist+rng.random()*5,d))
    if ws and i%17==0:
        u,v=min(ws,key=lambda q:dxy((x,y),q))
        d=('RIGHT' if u>x else 'LEFT') if abs(u-x)>abs(v-y) else ('DOWN' if v>y else 'UP')
        return {d,'FIRE'}
    return {max(opts)[1]} if opts else set(rng.choice(dirs))
def policy(r,i,rgb):
    if i<wait:return set()
    if i==wait:return {'FIRE'}
    if i==wait+1:return set()
    k=i-wait
    if a.profile=='pixel':return pixel_policy(rgb,k) if k%4==0 else desired
    if blind:
        # Restart pulses are fixed in time, not observer-driven.
        if k%181==0:return {'FIRE'}
        if a.profile=='blind':return set(rng.choice(dirs))|({'FIRE'} if rng.random()<.30 else set()) if k%9==0 else desired
        if a.profile=='panic':return set(rng.choice(dirs))|({'FIRE'} if rng.random()<.55 else set())
        if a.profile=='diagonal':return set(rng.choice(diag))|({'FIRE'} if k%17==0 else set())
        if a.profile=='reversal':return {card[(k+int(k//8))%4]}|({'FIRE'} if k%4<2 else set())
        if a.profile=='wall':return {card[(k//137+a.seed)%4]}|({'FIRE'} if k%53<5 else set())
        if a.profile=='prolonged':return ({card[(k//240)%4],'FIRE'} if k%240<3 else set()) if k%700<550 else {card[(k//17)%4]}
        if a.profile=='restart':return {card[(k//7)%4]}|({'FIRE'} if k%29==0 else set())
    if not active(r):return {'FIRE'} if i%2==0 else set()
    if a.profile=='mixed' and k%97<40:return set(rng.choice(dirs))|({'FIRE'} if k%3==0 else set())
    return route_policy(r,i) if i%4==0 else desired
def save_summary():
    summary=dict(rom_sha256=SHA,profile=a.profile,seed=a.seed,population=population,menu_wait=wait,frames=n,active=act,target=a.active,hist=dict(hist),counts=dict(counts),rooms=dict(rooms),unique_projected_states=len(visited),input_sha256=input_hash.hexdigest(),state_sha256=state_hash.hexdigest(),bad=bad,harness_error=harness_error)
    (a.out/'summary.json').write_text(json.dumps(summary,indent=2));record('campaign_summary',**summary)
record('identity',sha256=SHA,profile=a.profile,seed=a.seed,population=population,menu_wait=wait)
try:
    with gzip.open(a.out/'inputs.jsonl.gz','wb') as inp,gzip.open(a.out/'states.jsonl.gz','wb') as trace:
        with Session([str(BIN),'HEADLESS',str(rom)],'pachinko-ii',session_limit=1800 if a.video else 1100) as s:
            s.receive(monotonic()+30)
            rev=s.command('VERSION REVISION').decode();mapper=s.command('CARTRIDGE MAPPER').decode()
            assert mapper.strip()=='F6' and (('v0.57.2' in rev and not a.video) or (a.video and '2af86eb725739adbf3d9d45cea2ed69eea57da2a+dirty' in rev)),(rev,mapper)
            record('emulator',revision=rev,mapper=mapper,observer_only=a.video)
            old=peek(s,range(0x80,0xbb))
            for i in range(a.active*4+240):
                desired=policy(old if not blind and a.profile!='pixel' else None,i,latest_rgb)
                for b in sorted(held-desired):s.command('STICK LEFT NO'+b)
                for b in sorted(desired-held):s.command('STICK LEFT '+b)
                held=set(desired)
                line=(json.dumps(dict(index=i+1,buttons=sorted(desired)),separators=(',',':'))+'\n').encode()
                inp.write(line);input_hash.update(line)
                s.command('STEP FRAME');n+=1
                top,bottom,t=map(int,TV.fullmatch(s.command('TV FRAME').decode()).groups());hist[t]+=1
                new=peek(s,range(0x80,0xbb))
                is_active=active(old);act+=int(is_active)
                row=dict(index=n,active=is_active,scanlines=t,before=old,after=new,buttons=sorted(desired))
                line=(json.dumps(row,separators=(',',':'))+'\n').encode();trace.write(line);state_hash.update(line)
                if is_active:
                    rooms[old[0x3a]]+=1
                    visited.add(tuple([old[0],old[1],old[0x3a],old[4],old[0x2f]&127,*old[0x11:0x15],*old[0x16:0x1a],*old[0x20:0x24]]))
                    counts['shot_launch']+=int(not old[4] and bool(new[4]))
                    counts['diagonal_live_shot']+=int(old[4]!=0 and len(desired-{'FIRE'})==2)
                    counts['life_decrement']+=max(0,old[0x2c]-new[0x2c])
                    counts['exit_pending']+=int(new[0x33]==1)
                    if new[0x33]==1 and new[0x3a]==old[0x3a] and new[1] in (0,168) and old[0x2f]&127==2 and old[0x32]:
                        counts['physical_exit_geometry']+=1
                        award=45*sum(v==255 for v in new[0x20:0x24])
                        counts['exit_award_observations']+=1
                        if score(new)-score(old)!=award:counts['award_mismatch_or_cap']+=1
                    if old[4] and new[4]:counts['shot_displacement_'+str(max(abs(old[5]-new[5]),abs(old[6]-new[6])))]+=1
                if old[0x3a]!=new[0x3a]:counts['room_changes']+=1
                errors=check(old,new,t,n,desired)
                if errors or ff or (a.profile=='pixel' and n%4==0) or n%300==0:
                    pic=a.out/'capture.png';s.command('SCREENSHOT '+str(pic))
                    if t==262:rgb=native_picture(pic,(top,bottom))
                    else:
                        with Image.open(pic) as im:rgb=list(im.convert('RGB').resize((160,214),Image.Resampling.NEAREST).getdata())
                    if a.profile=='pixel':latest_rgb=rgb
                    if ff:ff.stdin.write(bytes(c for px in rgb for c in px))
                    if n%300==0:
                        counts['sampled_rgb_frames']+=1
                        (a.out/'sample-last.png').write_bytes(pic.read_bytes())
                    if errors:
                        (a.out/f'fault-{n}.png').write_bytes(pic.read_bytes())
                if errors:
                    bad.append(dict(row,flags=errors));inp.flush();trace.flush()
                    for cmd in ('CPU','RIOT TIMER','TV','CARTRIDGE MAPPER'):
                        record('fault_debug',command=cmd,result=s.command(cmd).decode())
                    break
                old=new
                if act>=a.active and (not a.video or n>=18050):break
                if n%1000==0:
                    save_summary()
except Exception as exc:
    harness_error=repr(exc)
    record('harness_error',error=harness_error)
    raise
finally:
    if ff:ff.stdin.close();assert ff.wait()==0
    (a.out/'capture.png').unlink(missing_ok=True)
    save_summary()
if bad:sys.exit(2)
if act<a.active:sys.exit(3)
