"""External v4 controller: RGB observations, public visible geometry and own action history only.
Door probes are explicitly hypotheses, not observations of RAM key state.
The frozen v3 policy and all original campaign evidence remain unchanged.
"""
from vision_agent import pixels, d, aim, firing_goals, LEGAL, path, retreat
from vision_agent import Agent as V3

class Agent(V3):
    def __init__(self,style,wait):
        self.profile=style
        super().__init__('expert' if style in ('survivor','destroyer') else style,wait)
    def reset(self,room):
        super().reset(room)
        self.contact=-100000
        self.last_key_seen=-100000
        self.quiet=0
        self.probe_after=0
        self.door_wait=0
        self.belief='unknown'
        self.visited=set()
        self.probes=0
        self.rejected_probes=0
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
        oldp=self.p
        self.stuck=self.stuck+1 if self.move and p==self.p else 0;self.p=p
        new=[];used=set()
        for n in obs['npcs']:
            candidates=[(d(n,q),i) for i,(q,t) in enumerate(self.tracks) if i not in used and f-t<=10 and d(n,q)<=12]
            if candidates:used.add(min(candidates)[1])
            new.append((n,f))
        new += [(q,t) for i,(q,t) in enumerate(self.tracks) if i not in used and f-t<=8 and all(d(q,n)>8 for n in obs['npcs'])]
        self.tracks=new;actors=[q for q,t in new]
        self.quiet=0 if actors else self.quiet+1
        # Remember contact over the disappearance window, rather than asking whether
        # the player is still near the previous key after eight further moves.
        if obs['key'] is not None:
            k=obs['key']
            if self.key is None or d(k,self.key)>3:self.contact=-100000
            self.key=k;self.last_key_seen=f;self.key_age=0
            if not obs['open']:
                self.held=False;self.belief='visible_key';self.door_wait=0
            if d(p,k)<=10 or (oldp is not None and d(oldp,k)<=10):self.contact=f
        elif self.key is not None:
            self.key_age+=1
            if d(p,self.key)<=10 or (oldp is not None and d(oldp,self.key)<=10):self.contact=f
            if self.key_age>=8 and self.contact>=self.last_key_seen-1 and f-self.contact<=24:
                self.held=True;self.key=None;self.nextplan=0;self.belief='contact_inferred';self.door_wait=0
            elif self.key_age>=80:
                self.key=None;self.belief='unknown';self.contact=-100000
        if obs['open']:
            self.held=True;self.key=None;self.belief='visible_open';self.door_wait=0
        # A carrier may die with the player already on the drop position: the key
        # can disappear before any image exposes it. After a sustained visually
        # quiet interval, try the public doorway. Never assume that unseen == dead.
        if not self.held and self.key is None and self.quiet>=36 and f>=self.probe_after:
            self.held=True;self.belief='door_probe';self.probes+=1;self.door_wait=0;self.nextplan=0
        y=159 if room%2 else 8
        outward='DOWN' if room%2 else 'UP'
        at_door=64<=p[0]<=88 and ((room%2 and p[1]>=159) or (room%2==0 and p[1]<=8))
        if self.held and not obs['open'] and at_door and oldp==p and self.move==outward:
            self.door_wait+=1
            if self.door_wait>=18:
                self.held=False;self.belief='probe_rejected';self.rejected_probes+=1
                self.probe_after=f+240;self.door_wait=0;self.nextplan=0;self.key=None;self.visited.clear()
        elif not at_door:self.door_wait=0
        if self.lastfire:self.lastfire=False;return None,False
        nearest=min(actors,key=lambda n:d(n,p)) if actors else None;near=d(p,nearest) if nearest else 999
        danger={'expert':13,'speedrunner':9,'score-hunter':11,'beginner':8}[self.style]
        margin={'expert':11,'speedrunner':6,'score-hunter':9,'beginner':5}[self.style]
        # Distinct bounded preferences; destroyer still exits once targets disappear.
        destroy= self.profile=='destroyer' and nearest is not None and self.key is not None and not self.held
        if self.held:
            goals={(x,y) for x in range(64,89)};goaltype='door'
            if at_door:self.move=outward;self.target='door';return self.move,False
        elif self.key is not None and not destroy:
            k=self.key;goals={q for q in LEGAL[room] if abs(q[0]-k[0])<=6 and abs(q[1]-k[1])<=7};goaltype='key'
        elif nearest is not None:goals=firing_goals(room,nearest);goaltype='hunt'
        else:
            # Search the visible, traversable room rather than an absorbing centre point.
            self.visited.update((x,y) for x in range(p[0]-12,p[0]+13) for y in range(p[1]-12,p[1]+13))
            goals={q for q in LEGAL[room] if q[0]%12==0 and q[1]%12==0 and q not in self.visited}
            if not goals:
                self.visited.clear();goals={q for q in LEGAL[room] if q[0]%12==0 and q[1]%12==0 and d(q,p)>12}
            goaltype='search'
        if not obs['shot'] and f-self.lastshot>=8:
            for n in sorted(actors,key=lambda n:d(n,p)):
                if (self.held or (self.key is not None and not destroy)) and d(n,p)>danger+5:continue
                if self.style=='score-hunter' and self.held and d(n,p)>14:continue
                shoot=aim(room,p,n)
                if shoot:self.lastfire=True;self.lastshot=f;self.move=None;self.nextplan=0;return shoot,True
        if near<danger or (self.profile=='survivor' and near<=16 and not self.held and self.key is None):
            self.move=retreat(room,p,actors);self.nextplan=0;return self.move,False
        if f>=self.nextplan or self.stuck>=3 or goaltype!=self.target or self.move is None:
            trail=path(room,p,goals,actors,margin) or path(room,p,goals,actors,max(5,margin-3)) or path(room,p,goals,[],0)
            self.move=trail[0] if trail else (retreat(room,p,actors) if not self.key else None)
            self.nextplan=f+min({'expert':5,'speedrunner':7,'score-hunter':4,'beginner':16}[self.style],next((i for i,x in enumerate(trail) if x!=self.move),len(trail)) or 1)
            self.target=goaltype
        return self.move,False
