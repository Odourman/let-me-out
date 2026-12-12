"""External controller policy v2; consumes only captured RGB and its own history.
Map/pose templates describe the visible art; no carrier, RNG, RAM or hidden state.
"""
import os,json,sys
from pathlib import Path
from collections import deque
import cv2,numpy as np
cv2.setNumThreads(1)
P=Path(__file__).resolve().parent;SRC=Path(os.environ.get('LMO_SOURCE',P/'src')).resolve();H=SRC/'rom/fullgame';sys.path.insert(0,str(H));os.environ['LMO_B_GEOMETRY']='1'
from map_bank import load_maps
from prove_progression import walkable
POSE=json.loads((H/'f46_player_poses.json').read_text());GAIT=json.loads((H/'aggression_gait.json').read_text())['phases'];GAIT[0]=json.loads((H/'animation_polish_v3.json').read_text())['large_male']
DIR={'LEFT':(-1,0),'RIGHT':(1,0),'UP':(0,-1),'DOWN':(0,1)};MUZZLE={'UP':(0,-1,6,0),'DOWN':(0,1,6,8),'LEFT':(-1,0,0,2),'RIGHT':(1,0,7,2)}
MAP=list(load_maps(SRC,H).values());WALL=np.array([np.repeat(np.repeat(np.array([[c=='#' for c in r] for r in m]),8,0),4,1) for m in MAP]);LEGAL=[set((x,y) for y in range(8,160) for x in range(153) if walkable(m,(x,y))) for m in MAP]
def d(a,b):return max(abs(a[0]-b[0]),abs(a[1]-b[1]))
def mask(rows):return np.array([[(v>>(7-i))&1 for i in range(8)] for v in rows],np.float32)
PLAYER=[mask(v) for n,v in POSE.items() if n!='key'];PLAYER += [np.ascontiguousarray(m[:,::-1]) for m in PLAYER];NPC=[mask(m) for pair in GAIT for m in pair];KEY=[mask(POSE['key'])]
def match(img,templates,threshold=.80,maxn=1):
    work=img.astype(np.float32);hits=[]
    for _ in range(maxn):
        if work.sum()<5:break
        sums=cv2.boxFilter(work,-1,(8,9),anchor=(0,0),normalize=False,borderType=cv2.BORDER_CONSTANT)[:168,:153];best=None
        for m in templates:
            overlap=cv2.matchTemplate(work,m,cv2.TM_CCORR);score=(2*overlap-.4*np.maximum(0,sums-overlap))/(m.sum()+sums+1e-6);_,v,_,(x,y)=cv2.minMaxLoc(score)
            if best is None or v>best[0]:best=v,x,y,m
        v,x,y,m=best
        if v<threshold:break
        hits.append((x,y,float(v)));work[y:y+9,x:x+8]*=1-m
    return hits,work

def pixels(im):
    w=im[13:189];m={k:np.all(w==v,axis=2) for k,v in {'player':(255,255,41),'key':(255,255,47),'npc':(255,255,254),'wall':(199,107,33)}.items()};errs=np.count_nonzero(WALL[:,8:168,4:156]!=m['wall'][None,8:168,4:156],axis=(1,2));room=int(np.argmin(errs)) if min(errs)<180 else None
    if room is None:return dict(room=None,player=None,npcs=[],key=None,shot=False,open=False,wall_error=int(min(errs)))
    pp,res=match(m['player'],PLAYER,.76);nn,_=match(m['npc'],NPC,.78,4);kk,_=match(m['key'],KEY,.72);edge=m['wall'][0:8,64:96] if room%2==0 else m['wall'][168:176,64:96]
    return dict(room=room,player=pp[0][:2] if pp else None,npcs=[q[:2] for q in nn],key=kk[0][:2] if kk else None,shot=bool((res>.5).sum()==1),open=int(edge.sum())<48,wall_error=int(min(errs)))
def clear(room,x,y):return 0<=x<160 and 0<=y<176 and MAP[room][y//8][x//4]=='.'
def aim(room,p,n):
    for name,(dx,dy,mx,my) in MUZZLE.items():
        for t in range(75):
            x=p[0]+mx+t*dx;y=p[1]+my+t*dy
            if not clear(room,x,y):break
            if n[0]<=x<n[0]+8 and n[1]<=y<n[1]+9:
                if t>=9:return name
                break
    return None
def firing_goals(room,n):
    goals=set();cx,cy=n
    for dx,dy,mx,my in MUZZLE.values():
        edge=[(cx if dx>0 else cx+7,y) for y in range(cy,cy+9)] if dx else [(x,cy if dy>0 else cy+8) for x in range(cx,cx+8)]
        for tx,ty in edge:
            for t in range(1,75):
                x,y=tx-t*dx,ty-t*dy
                if not clear(room,x,y):break
                q=x-mx,y-my
                if t>=11 and q in LEGAL[room]:goals.add(q)
    return goals
def path(room,start,goals,actors,margin):
    if not goals:return []
    free=LEGAL[room];blocked=set()
    for x,y in actors:blocked.update((xx,yy) for xx in range(x-margin,x+margin+1) for yy in range(y-margin-1,y+margin+2))
    goals=goals-blocked
    if not goals:return []
    q=deque([start]);prev={start:None};end=None
    while q:
        v=q.popleft()
        if v in goals:end=v;break
        for name,(dx,dy) in DIR.items():
            n=v[0]+dx,v[1]+dy
            if n in free and n not in prev and n not in blocked:prev[n]=(v,name);q.append(n)
    if end is None:return []
    result=[]
    while prev[end] is not None:end,name=prev[end];result.append(name)
    return result[::-1]
def retreat(room,p,actors):
    opts=[]
    for name,(dx,dy) in DIR.items():
        v=p;length=0
        for k in range(8):
            n=v[0]+dx,v[1]+dy
            if n not in LEGAL[room]:break
            v=n;length+=1
        if length:opts.append((min((d(v,a) for a in actors),default=100)+length*.2,name))
    return max(opts)[1] if opts else None
class Agent:
    def __init__(self,style,wait):self.style=style;self.wait=wait;self.lastfire=False;self.lastshot=-100;self.target='';self.reset(None)
    def reset(self,room):self.room=room;self.p=None;self.key=None;self.key_age=0;self.held=False;self.tracks=[];self.nextplan=0;self.stuck=0;self.move=None
    def act(self,obs,f):
        if f<=self.wait:return None,f==self.wait
        if obs is None:return None,False
        room=obs['room'];p=obs['player']
        if room is None:
            if self.room is not None:self.reset(None)
            return None,f%40==0
        if room!=self.room:self.reset(room)
        if p is None:
            if self.held and obs['open'] and self.move in ('UP','DOWN'):return self.move,False
            return None,False
        if self.p is not None and d(p,self.p)>24:self.reset(room)
        self.stuck=self.stuck+1 if self.move and p==self.p else 0;self.p=p
        new=[];used=set()
        for n in obs['npcs']:
            candidates=[(d(n,q),i) for i,(q,t) in enumerate(self.tracks) if i not in used and f-t<=10 and d(n,q)<=12]
            if candidates:used.add(min(candidates)[1])
            new.append((n,f))
        new += [(q,t) for i,(q,t) in enumerate(self.tracks) if i not in used and f-t<=8 and all(d(q,n)>8 for n in obs['npcs'])];self.tracks=new;actors=[q for q,t in new]
        if obs['key'] is not None:self.key=obs['key'];self.key_age=0;self.held=False
        elif self.key is not None:
            self.key_age+=1
            if self.key_age>=8 and d(p,self.key)<=10:self.held=True;self.key=None;self.nextplan=0
            elif self.key_age>=80:self.key=None
        if obs['open']:self.held=True;self.key=None
        if self.lastfire:self.lastfire=False;return None,False
        nearest=min(actors,key=lambda n:d(n,p)) if actors else None;near=d(p,nearest) if nearest else 999;danger={'expert':13,'speedrunner':9,'score-hunter':11,'beginner':8}[self.style];margin={'expert':11,'speedrunner':6,'score-hunter':9,'beginner':5}[self.style]
        if self.held:
            y=159 if room%2 else 8;goals={(x,y) for x in range(64,89)};goaltype='door'
            if 64<=p[0]<=88 and ((room%2 and p[1]>=159) or (room%2==0 and p[1]<=8)):
                self.move='DOWN' if room%2 else 'UP';return self.move,False
        elif self.key is not None:
            k=self.key;goals={q for q in LEGAL[room] if abs(q[0]-k[0])<=6 and abs(q[1]-k[1])<=7};goaltype='key'
        elif nearest is not None:goals=firing_goals(room,nearest);goaltype='hunt'
        else:goals={q for q in LEGAL[room] if d(q,(80,80))<=8};goaltype='search'
        if not obs['shot'] and f-self.lastshot>=8:
            for n in sorted(actors,key=lambda n:d(n,p)):
                if (self.held or self.key is not None) and d(n,p)>danger+5:continue
                if self.style=='score-hunter' and self.held and d(n,p)>14:continue
                shoot=aim(room,p,n)
                if shoot:self.lastfire=True;self.lastshot=f;self.move=None;self.nextplan=0;return shoot,True
        if near<danger:self.move=retreat(room,p,actors);self.nextplan=0;return self.move,False
        if f>=self.nextplan or self.stuck>=3 or goaltype!=self.target or self.move is None:
            trail=path(room,p,goals,actors,margin) or path(room,p,goals,actors,max(5,margin-3)) or path(room,p,goals,[],0)
            self.move=trail[0] if trail else (retreat(room,p,actors) if not self.key else None);self.nextplan=f+min({'expert':5,'speedrunner':7,'score-hunter':4,'beginner':16}[self.style],next((i for i,x in enumerate(trail) if x!=self.move),len(trail)) or 1);self.target=goaltype
        return self.move,False
