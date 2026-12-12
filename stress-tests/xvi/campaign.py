#!/usr/bin/env python3
"""XVI stress campaign: pixel-only adaptive policy, fixed-input matched controls.
Diagnostic PEEK data is logged AFTER action selection and never passed to Policy.
No POKE, patch, reset, hidden carrier or random-state reads.
"""
import argparse, csv, gzip, hashlib, heapq, json, os, random, re, subprocess, sys
from collections import Counter, deque
from pathlib import Path
from time import monotonic
import numpy as np
from PIL import Image
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'rom/fullgame'))
import capture
from capture import Session
from replay import peek
capture.record=lambda *a,**k:None
STYLES=('beginner','casual','expert','speedrunner','pacifist','destroyer','score-hunter','survivor','camper','panic','explorer','saboteur')
DIR={'LEFT':(-1,0),'RIGHT':(1,0),'UP':(0,-1),'DOWN':(0,1)}
HASH={'B':'afbcb864e7a0dcb017cc60d9c3fbb008687666d60134a9d7d0c76e82b3469149','HUD':'e22b375c3a0b8d3776c94f080436dc1a918cefdf077988df405fd47a5fea5390','DEATH':'204861e660d8c771157135e229ea395ffe89da7c1ef2aa23f397a5cbf9691248'}
TV=re.compile(rb'top: (\d+), bottom: (\d+), total: (\d+)\n')
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(1048576),b''):h.update(chunk)
    return h.hexdigest()
def dist(a,b):return max(abs(a[0]-b[0]),abs(a[1]-b[1]))
def blobs(mask):
    # Merge disconnected limb pixels with a two-pixel neighbourhood.
    pts=set(zip(*np.nonzero(mask))); found=[]
    while pts:
        q=[pts.pop()]; part=q[:]
        while q:
            y,x=q.pop()
            for dy in (-2,-1,0,1,2):
                for dx in (-2,-1,0,1,2):
                    p=(y+dy,x+dx)
                    if p in pts:pts.remove(p);q.append(p);part.append(p)
        if len(part)>=5:
            ys,xs=zip(*part);found.append((int(round(sum(xs)/len(xs))),int(round(sum(ys)/len(ys))),len(part)))
    return sorted(found,key=lambda p:(-p[2],p[0],p[1]))
def rgb_image(path,bounds):
    top,bottom=bounds
    with Image.open(path) as im:
        arr=np.asarray(im.convert('RGB').resize((160,bottom-top+1),Image.Resampling.NEAREST))
    out=np.full((214,160,3),6,dtype=np.uint8)
    lo,hi=max(top,29),min(bottom+1,243)
    if lo<hi:out[lo-29:hi-29]=arr[lo-top:hi-top]
    return out
class Policy:
    def __init__(self,style,seed):
        self.style=style;self.rng=random.Random(seed);self.last=None;self.player=None;self.visits=Counter();self.still=0;self.known_key=None;self.key_memory=0;self.tracked=[];self.last_wall=None;self.menu_fire=False;self.actor_age=0
        self.period=dict(beginner=27,casual=12,expert=4,speedrunner=3,pacifist=10,destroyer=5,**{'score-hunter':5},survivor=5,camper=18,panic=3,explorer=9,saboteur=2)[style]
    def decide(self,img,f):
        if img is None:return (None,f%32==0)
        s=self.style;r=self.rng
        R,G,B=(img[:,:,i].astype(np.int16) for i in range(3))
        wall=(R>100)&(R>G+25)&(G>B+15)&(B<120)
        wall[:15]=False;wall[191:]=False
        if wall.sum()<900:
            self.player=None;self.known_key=None;self.tracked=[];self.menu_fire=not self.menu_fire;return (None,self.menu_fire)
        # Exact Gopher palette separates visible yellow player and gold key.
        yellow=(R>=220)&(G>=220)&(B<=43)
        gold=(R>=220)&(G>=220)&(B>=44)&(B<=80)
        white=(R>=220)&(G>=220)&(B>=220)
        for mask in (yellow,gold,white):mask[:23]=False;mask[184:]=False
        pp=blobs(yellow);gg=blobs(gold);nn=blobs(white)
        if not pp:
            return (self.last if self.last else r.choice(tuple(DIR)),s=='panic' and f%6==0)
        p=min(pp,key=lambda q:dist(q,self.player))[:2] if self.player else pp[0][:2]
        self.still=self.still+1 if self.player==p else 0;self.player=p
        self.visits[p[0]//12,p[1]//12]+=1
        actors=[q[:2] for q in nn if q[2]>=5]
        if actors:self.tracked=actors;self.actor_age=0
        else:
            self.actor_age+=1
            actors=self.tracked[:] if self.actor_age<=3 else []
        key=gg[0][:2] if gg else None
        if key:self.known_key=key;self.key_memory=12
        elif self.key_memory>0:
            self.key_memory-=1
            if self.known_key and dist(p,self.known_key)>10:key=self.known_key
        else:self.known_key=None
        # A visible open aperture is evidence of an unlocked exit. Do not read the lock state.
        openings=[]
        for y in (18,187):
            for x in range(64,96):
                if not wall[y,x] and not wall[y,max(0,x-3)] and not wall[y,min(159,x+3)]:
                    openings.append((x,y))
        # A tiny negative keyhole alone is not a full opening.
        door=None
        for y in (18,187):
            xs=[x for x,yy in openings if yy==y]
            if len(xs)>=18:door=(sum(xs)//len(xs),y);break
        nearest=min(actors,key=lambda q:dist(p,q)) if actors else None
        near=dist(p,nearest) if nearest else 999
        def safe(x,y):
            if not (4<=x<=155 and 19<=y<=186):return False
            return not wall[max(0,y-3):y+4,max(0,x-3):x+4].any()
        def clearance(q):return min((dist(q,n) for n in actors),default=100)
        def walk(target,risk):
            if target is None:return r.choice(tuple(DIR))
            # Coarse Dijkstra on raster-derived wall mask; no hidden map.
            step=4;start=p;queue=[(0,0,start,None)];cost={start:0};seq=0;best=None
            while queue and seq<2500:
                c,_,v,first=heapq.heappop(queue)
                if c!=cost[v]:continue
                if best is None or dist(v,target)<best[0]:best=(dist(v,target),first)
                if dist(v,target)<=4 and first:return first
                for d,(dx,dy) in DIR.items():
                    n=(v[0]+step*dx,v[1]+step*dy)
                    if not all(safe(v[0]+i*dx,v[1]+i*dy) for i in range(1,step+1)):continue
                    nc=c+step+risk*max(0,15-clearance(n))/4
                    if nc<cost.get(n,1e9):
                        cost[n]=nc;seq+=1;heapq.heappush(queue,(nc,seq,n,first or d))
            return best[1] if best and best[1] else None
        def retreat():
            opts=[]
            for d,(dx,dy) in DIR.items():
                q=p
                for k in range(1,9):
                    n=(p[0]+dx*k,p[1]+dy*k)
                    if not safe(*n):break
                    q=n
                if q!=p:opts.append((clearance(q)+dist(p,q)*.1,d))
            return max(opts)[1] if opts else None
        def aim(q):
            if q is None:return None
            dx,dy=q[0]-p[0],q[1]-p[1]
            if abs(dx)<=4 and 8<=abs(dy)<=75:
                if not wall[min(p[1],q[1]):max(p[1],q[1])+1,p[0]].any():return 'DOWN' if dy>0 else 'UP'
            if abs(dy)<=4 and 8<=abs(dx)<=75:
                if not wall[p[1],min(p[0],q[0]):max(p[0],q[0])+1].any():return 'RIGHT' if dx>0 else 'LEFT'
            return None
        def hunt(risk):
            if nearest is None:return walk((80,100),risk)
            d=aim(nearest)
            if d:return d,True
            firing=[(nearest[0]+dx*18,nearest[1]+dy*18) for dx,dy in DIR.values()]
            firing=[q for q in firing if safe(*q)]
            target=min(firing,key=lambda q:dist(p,q)+risk*max(0,18-clearance(q))) if firing else nearest
            return walk(target,risk),False
        def goal(risk):
            if door:
                if abs(p[0]-door[0])<13 and abs(p[1]-door[1])<12:return ('UP' if door[1]<100 else 'DOWN',False)
                return walk(door,risk),False
            if key:return walk(key,risk),False
            h=hunt(risk);return h if isinstance(h,tuple) else (h,False)
        if s=='beginner':
            if r.random()<.35:a=(None,r.random()<.15)
            elif r.random()<.6:a=(r.choice(tuple(DIR)),r.random()<.25)
            else:a=goal(.2)
        elif s=='casual':a=(retreat(),False) if near<10 else goal(.6)
        elif s=='expert':a=(retreat(),False) if near<11 else goal(1.7)
        elif s=='speedrunner':a=goal(.05)
        elif s=='pacifist':
            a=(retreat(),False) if near<12 else goal(1.4)
            if a[1] and (key or door or near>40 or f%40>=self.period):a=(a[0],False)
        elif s=='destroyer':
            h=hunt(.3);a=(h if isinstance(h,tuple) else (h,False)) if actors else goal(.3)
        elif s=='score-hunter':
            a=(retreat(),False) if near<13 else goal(2.2)
            if key or door:a=(a[0],False)
        elif s=='survivor':
            a=(retreat(),False) if near<26 else goal(3.2)
            if near<14 and aim(nearest):a=(aim(nearest),True)
        elif s=='camper':
            if near<13:a=(retreat(),False)
            elif aim(nearest) and f%90<self.period:a=(aim(nearest),True)
            elif f%360<120:
                corners=[q for q in ((12,30),(148,30),(12,176),(148,176)) if safe(*q)]
                a=(walk(max(corners,key=clearance),2.0),False) if corners else (None,False)
            else:a=(None,False)
        elif s=='panic':a=(r.choice(tuple(DIR)),r.random()<.8) if near<35 else (r.choice(tuple(DIR)),r.random()<.3)
        elif s=='explorer':
            candidates=[(x,y) for x in range(12,150,12) for y in range(28,181,12) if safe(x,y)]
            target=min(candidates,key=lambda q:(self.visits[q[0]//12,q[1]//12],dist(p,q))) if candidates else p
            a=(walk(target,.4),bool(aim(nearest) and f%80<self.period))
        else:
            # Legal cardinal input only: repeated edge contacts, reversals, held/released fire.
            if f%240<80:a=('UP' if f%8<4 else 'DOWN',True)
            elif f%240<160:a=('LEFT' if f%4<2 else 'RIGHT',f%16<8)
            else:a=(walk(nearest,.0) if nearest else r.choice(tuple(DIR)),f%20<18)
        if self.still>=6 and s not in ('camper','saboteur'):
            a=(r.choice(tuple(DIR)),a[1]);self.still=0
        self.last=a[0];return a
class Fixed:
    def __init__(self,style,seed):
        self.r=random.Random(seed);self.style=STYLES.index(style);self.last=None
    def decide(self,img,f):
        if f<32+self.rseed:return (None,False)
        if f==32+self.rseed:return (None,True)
        n=f-33-self.rseed
        # Identical by frame across all three ROMs; no observations used.
        period=(27,12,4,3,10,5,5,5,18,3,9,2)[self.style]
        if n%period==0:self.last=self.r.choice(tuple(DIR)+(None,))
        fire=(n%(47,29,17,13,113,7,37,43,91,5,61,3)[self.style]==0)
        if self.style==8 and n%240>60:self.last=None
        if self.style==11:self.last=tuple(DIR)[(n//2)%4];fire=n%40<35
        if n%360==0:fire=True
        return self.last,fire
def diag(s):
    z=peek(s,[0x80,0x81,0x84,0x85,0x86,0xa9,0xac,0xaa,0xab,0xba,0xaf,0xb3,*range(0x91,0x95),*range(0x96,0x9a),*range(0xa0,0xa4),0x280,0x0c])
    return dict(player=z[:2],shot=z[2],projectile=z[3:5],mode=z[5],lives=z[6],score=z[7]+256*z[8],room=z[9],key=z[10]&127,done=z[11],npcs=list(zip(z[12:16],z[16:20],z[20:24])),pins=z[24:26])
def active(z):return z['mode']<128 and z['lives']>0 and z['done']==0
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--rom',required=True,type=Path);p.add_argument('--variant',choices=HASH,required=True)
    p.add_argument('--style',choices=STYLES,required=True);p.add_argument('--seed',type=int,required=True)
    p.add_argument('--mode',choices=('adaptive','matched'),required=True);p.add_argument('--frames',type=int,required=True)
    p.add_argument('--out',required=True,type=Path);p.add_argument('--emulator',required=True,type=Path)
    p.add_argument('--video',action='store_true');p.add_argument('--pcm',action='store_true');a=p.parse_args()
    o=a.out.resolve();o.mkdir(parents=True,exist_ok=False)
    assert a.rom.stat().st_size==16384 and sha(a.rom)==HASH[a.variant]
    if a.pcm:os.environ['LMO_PCM_PREFIX']=str(o/'tia')
    else:os.environ.pop('LMO_PCM_PREFIX',None)
    agent=Policy(a.style,a.seed) if a.mode=='adaptive' else Fixed(a.style,a.seed)
    if a.mode=='matched':agent.rseed=a.seed%97
    (o/'identity.json').write_text(json.dumps(dict(variant=a.variant,sha256=sha(a.rom),style=a.style,seed=a.seed,mode=a.mode,frames_requested=a.frames,decision_input='RGB only' if a.mode=='adaptive' else 'fixed PRNG sequence',diagnostic='read-only after action; no hidden carrier/RNG',emulator_sha256=sha(a.emulator)),indent=2))
    video=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','160x214','-r','31469/524','-i','-','-c:v','ffv1','-level','3','-pix_fmt','bgr0',str(o/'raw-video.mkv')],stdin=subprocess.PIPE) if a.video else None
    counts=Counter(); rooms={i:Counter() for i in range(4)}; old=None;img=None;last_action=(None,False);current=(None,False);prev_img=None;pending=[];bad_saved=0;scoremax=0;input_hash=hashlib.sha256();state_hash=hashlib.sha256();rgb_hash=hashlib.sha256();menu_wait=32+a.seed%97
    try:
        with gzip.open(o/'trace.jsonl.gz','wt') as log, Session([str(a.emulator.resolve()),'HEADLESS',str(a.rom.resolve())],'xvi-stress',session_limit=20000) as s:
            s.receive(monotonic()+30)
            (o/'emulator.txt').write_bytes(s.command('VERSION REVISION')+s.command('CARTRIDGE MAPPER'))
            assert b'F6' in (o/'emulator.txt').read_bytes()
            for f in range(a.frames+1):
                # Pixel-only decisions, with intentional personality-specific reaction periods.
                if a.mode=='matched':current=agent.decide(None,f)
                elif f<menu_wait:current=(None,False)
                elif f==menu_wait:current=(None,True)
                elif f==menu_wait+1:current=(None,False)
                elif f%agent.period==0:current=agent.decide(img,f)
                d,fire=current; ld,lf=last_action
                if d!=ld:
                    if ld:s.command('STICK LEFT NO'+ld)
                    if d:s.command('STICK LEFT '+d)
                if fire!=lf:s.command('STICK LEFT '+('FIRE' if fire else 'NOFIRE'))
                last_action=current
                s.command('STEP FRAME')
                m=TV.fullmatch(s.command('TV FRAME'));assert m
                top,bottom,lines=map(int,m.groups())
                z=diag(s);expected=255-{'LEFT':64,'RIGHT':128,'UP':16,'DOWN':32,None:0}[d]
                assert z['pins'][0]==expected and bool(z['pins'][1]&128)==(not fire),(f,current,z['pins'])
                events=[];counts['frames']+=1;counts['scanlines_'+str(lines)]+=1
                room=rooms.get(z['room'])
                if active(z):
                    counts['active_frames']+=1
                    if room is not None:room['active_frames']+=1
                scoremax=max(scoremax,z['score'])
                if old:
                    if z['done']==1 and old['done']!=1:events.append('exit')
                    if z['done']>=3 and old['done']<3:events.append('death')
                    if z['lives']>old['lives'] and old['lives']>0:events.append('extra_life_or_reset')
                    if old['lives']==0 and z['lives']>0:events.append('restart')
                    if z['shot'] and not old['shot']:events.append('shot_start')
                    if z['key']==1 and old['key']==0:events.append('key_drop')
                    if z['key']==2 and old['key']==1:events.append('key_pickup')
                    if z['room']==old['room'] and active(old) and active(z):
                        for n,mn in zip(old['npcs'],z['npcs']):
                            if n[2]==255 and mn[2]!=255:events.append('npc_live_to_nonlive')
                    if d and z['player']==old['player'] and active(z):events.append('blocked_or_still')
                if lines!=262 and f!=0:events.append('raster_deviation')
                take=a.video or (a.mode=='adaptive' and f%agent.period==0) or f%120==0 or bool(set(events)-{'blocked_or_still'})
                rgbhash=None
                if take:
                    tmp=o/'current.png';s.command('SCREENSHOT '+str(tmp))
                    img=rgb_image(tmp,(top,bottom));rgbhash=hashlib.sha256(img.tobytes()).hexdigest()
                    if video and f>0:video.stdin.write(img.tobytes())
                    for n in pending:Image.fromarray(img).save(o/f'witness-{n}-after.png')
                    pending=[]
                    if active(z) and old and active(old) and z['room']==old['room']:
                        # Conservative candidate detection: neither previous nor current logical box contains white.
                        # Not a formal sprite oracle (raster and motion alignment require separate review).
                        w=(img[:,:,0]>=220)&(img[:,:,1]>=220)&(img[:,:,2]>=220)
                        for j,(x,y,life) in enumerate(z['npcs']):
                            ox,oy,ol=old['npcs'][j]
                            if life==ol==255 and not w[max(0,y+15):min(214,y+24),max(0,x):min(160,x+8)].any() and not w[max(0,oy+15):min(214,oy+24),max(0,ox):min(160,ox+8)].any():
                                events.append('npc_absent_candidate_'+str(j))
                    important=any(e!='blocked_or_still' for e in events)
                    if important and bad_saved<200:
                        if prev_img is not None:Image.fromarray(prev_img).save(o/f'witness-{f}-before.png')
                        Image.fromarray(img).save(o/f'witness-{f}-during.png');pending.append(f);bad_saved+=1
                    prev_img=img.copy()
                for e in events:
                    counts[e]+=1
                    if room is not None:room[e]+=1
                log.write(json.dumps(dict(frame=f,scanlines=lines,action=[d,fire],state=z,events=events,rgb_sha256=rgbhash),separators=(',',':'))+'\n')
                input_hash.update(json.dumps([d,fire],separators=(',',':')).encode()+b'\n');state_hash.update(json.dumps([lines,z],sort_keys=True,separators=(',',':')).encode()+b'\n')
                if rgbhash:rgb_hash.update(bytes.fromhex(rgbhash))
                old=z
                if f%1000==0:print(a.variant,a.style,a.seed,f,dict(counts),flush=True)
    finally:
        if video:
            video.stdin.close();assert video.wait()==0
    (o/'summary.json').write_text(json.dumps(dict(counts=counts,rooms=rooms,scoremax=scoremax,final=old,input_sha256=input_hash.hexdigest(),state_sha256=state_hash.hexdigest(),rgb_sequence_sha256=rgb_hash.hexdigest()),indent=2))
    if a.pcm and a.video:
        rows=list(csv.DictReader((o/'tia.frames.csv').open()))
        assert len(rows)>=a.frames+1,(len(rows),a.frames+1)
        rows=rows[:a.frames+1];ends=[int(x['samples']) for x in rows]
        pcm=(o/'tia.s16le').read_bytes()
        assert len(pcm)>=ends[-1]*2
        # Exact frame/sample synchronization for all regular frames after startup.
        good=all(int(x['scanlines'])==262 for x in rows[1:]) and all(b-a==524 for a,b in zip(ends,ends[1:]))
        trimmed=pcm[ends[0]*2:ends[-1]*2];(o/'tia-trimmed.s16le').write_bytes(trimmed)
        samples=np.frombuffer(trimmed,dtype='<i2').astype(np.int32)
        (o/'audio-summary.json').write_text(json.dumps(dict(qualified_sync=good,samples=len(samples),peak=int(np.max(np.abs(samples))),zero_fraction=float(np.mean(samples==0)),clip_sample_count=int(np.sum(np.abs(samples)>=32767)),pcm_sha256=hashlib.sha256(trimmed).hexdigest(),native_rate=31469,video_rate='31469/524'),indent=2))
        if good:subprocess.run(['ffmpeg','-v','error','-y','-i',str(o/'raw-video.mkv'),'-f','s16le','-ar','31469','-ac','1','-i',str(o/'tia-trimmed.s16le'),'-c:v','copy','-c:a','flac',str(o/'gameplay-native.mkv')],check=True)
    files=sorted(x for x in o.rglob('*') if x.is_file() and x.name!='SHA256SUMS.txt')
    (o/'SHA256SUMS.txt').write_text(''.join(f'{sha(x)}  {x.relative_to(o)}\n' for x in files))
if __name__=='__main__':main()
