"""Key-blind controller-only policy; public-equivalent logical positions, not human vision.
No fixture writes. Stops on actual life/room transitions; preserves all input.
"""
import argparse,hashlib,random,json,subprocess
from collections import Counter,deque
from pathlib import Path
from time import monotonic
from capture import BIN,Session,record
import capture
from functools import lru_cache
# Transport suppressed only; high-level events and pin readbacks kept.
capture.record=lambda *args,**kwargs:None
from prove_progression import walkable,aim_for,DIRECTIONS
from door_trial import controller
from replay import peek
from map_bank import load_maps,MAPS
from build import ROOT,HERE
from aperture_audit import native_picture,TV
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('out',type=Path);p.add_argument('--exits',type=int,default=10);p.add_argument('--limit',type=int,default=14000);p.add_argument('--seed',type=int,default=1);p.add_argument('--menu-wait',type=int,default=24);p.add_argument('--video',action='store_true');p.add_argument('--exit-test',action='store_true');p.add_argument('--longplay',action='store_true');a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);out=a.out.resolve()
record('identity',sha256=hashlib.sha256(a.rom.read_bytes()).hexdigest(),seed=a.seed,menu_wait=a.menu_wait,controller_only=True,policy="nearest-chebyshev-key-blind-v1",observation="read-only public-equivalent positions; no carrier/RNG; dropped key coordinates only")
rng=random.Random(a.seed);maps=list(load_maps(ROOT,HERE).values());legal=[{(x,y) for y in range(8,160) for x in range(153) if walkable(rows,(x,y))} for rows in maps];index=0;counts=Counter();exits=0;deaths=0;active=0;restarts=0;direction=None;firing=False;last_room=None;last_lives=None
video=None
if a.video:video=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','160x214','-r','60000/1001','-i','-','-vf','scale=640:480:flags=neighbor,setsar=1','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',str(out/'gameplay-silent.mp4')],stdin=subprocess.PIPE)
with Session([str(BIN),'HEADLESS',str(a.rom.resolve())],'key-blind',session_limit=2400) as s:
 s.receive(monotonic()+30)
 def set_input(d,fire=False):
  global direction,firing
  if d!=direction:controller(s,d);direction=d
  if fire!=firing:s.command('STICK LEFT FIRE' if fire else 'STICK LEFT NOFIRE');firing=fire
 def observe():
  pos=tuple(peek(s,[0x80,0x81]));nx,ny,life=(peek(s,range(start,start+5)) for start in (0x91,0x96,0xa0))
  key=peek(s,[0xaf])[0]&127
  keypos=tuple(peek(s,[0xb0,0xb1])) if key==1 else None
  return pos,list(zip(nx,ny,life)),key,keypos
 def step():
  global index,active
  pins=peek(s,[0x280,0x0c]);exp=255-{'LEFT':64,'RIGHT':128,'UP':16,'DOWN':32,None:0}[direction];assert pins[0]==exp and bool(pins[1]&128)==(not firing),(index,pins,direction,firing)
  s.command('STEP FRAME');index+=1
  b=TV.fullmatch(s.command('TV FRAME').decode());assert b
  total=int(b[3]);counts[total]+=1
  assert total==262 or (index==1 and total==35),(index,total)
  mode,life,room,done=peek(s,[0xa9,0xac,0xba,0xb3]);active+=int(mode<128 and life>0 and done==0 and total==262)
  if a.video or total!=262:
   im=out/'capture.png' if total==262 else out/f'bad-{index}.png';s.command(f'SCREENSHOT {im}')
   if video:video.stdin.write(bytes(c for px in native_picture(im,(int(b[1]),int(b[2]))) for c in px))
  pos,npcs,key,keypos=observe();shot,hunt=peek(s,[0x84,0x88]);record("observation",frame=index,mode=mode,lives=life,room=room,done=done,player=pos,npcs=npcs,key=key,keypos=keypos,shot=shot,hunt=hunt,scanlines=total,pins=pins,direction=direction,fire=firing)
  return mode,life,room,done,total
 for _ in range(a.menu_wait):step()
 set_input(None,True);step();set_input(None);step()
 def route(room,start,goals,actors,margin):
  free=legal[room];q=deque([start]);paths={start:None};cost={start:0};dest=None
  while q:
   v=q.popleft()
   if v in goals:dest=v;break
   for d,(dx,dy) in DIRECTIONS.items():
    n=v[0]+dx,v[1]+dy
    if n not in free or n in paths or any(abs(n[0]-x)<=margin and abs(n[1]-y)<=margin+1 for x,y in actors):continue
    paths[n]=(v,d);cost[n]=cost[v]+1;q.append(n)
  if dest is None:return []
  result=[]
  while paths[dest]:dest,d=paths[dest];result.append(d)
  return result[::-1]
 # Exact F46 cardinal muzzle offsets, instead of the earlier center-origin approximation.
 MUZZLES={"UP":(0,-1,6,0),"DOWN":(0,1,6,8),"LEFT":(-1,0,0,2),"RIGHT":(1,0,7,2)}
 def clear(rows,x,y):return 0<=x<160 and 0<=y<176 and rows[y//8][x//4]=="."
 def aim_for(rows,player,npc):
  x,y=player;cx,cy,_=npc
  for label,(dx,dy,mx,my) in MUZZLES.items():
   bx,by=x+mx,y+my
   for t in range(75):
    xx,yy=bx+t*dx,by+t*dy
    if not clear(rows,xx,yy):break
    if cx<=xx<cx+8 and cy<=yy<cy+9:
     if t>=9:return label
     break
  return None
 @lru_cache(maxsize=256)
 def firing_goals(room,target):
  cx,cy,_=target;free=legal[room];rows=maps[room];result=set()
  # Reverse each actual wall-clear cardinal ray from the visible AABB. No carrier/RNG inspection.
  for label,(dx,dy,mx,my) in MUZZLES.items():
   edge=[(cx if dx>0 else cx+7,yy) for yy in range(cy,cy+9)] if dx else [(xx,cy if dy>0 else cy+8) for xx in range(cx,cx+8)]
   for tx,ty in edge:
    for t in range(1,75):
     bx,by=tx-t*dx,ty-t*dy
     if not clear(rows,bx,by):break
     q=(bx-mx,by-my)
     if t>=11 and q in free:result.add(q)
  return result
 def retreat(room,pos,actors):
  free=legal[room];best=None
  for d,(dx,dy) in DIRECTIONS.items():
   v=pos;distance=0
   for j in range(8):
    n=v[0]+dx,v[1]+dy
    if n not in free:break
    v=n;distance+=1
   if distance:
    safety=min(max(abs(v[0]-x),abs(v[1]-y)) for x,y in actors) if actors else 100
    score=safety+distance*.2
    if best is None or score>best[0]:best=(score,d,min(distance,6))
  return (best[1],best[2]) if best else (None,1)
 while index<a.limit:
  mode,lives,room,done=peek(s,[0xa9,0xac,0xba,0xb3]);assert room<4
  if done==1:
   exits+=1;lo,hi=peek(s,[0xaa,0xab]);record('exit_room',frame=index,room=MAPS[room],edge='bottom' if room&1 else 'top',score=lo+256*hi,lives=lives,level=mode)
   s.command(f'SCREENSHOT {out}/exit-{exits}.png');set_input(None);step()
   if a.exit_test:break
   continue
  if done>=3:
   deaths+=1;record('death',frame=index,room=MAPS[room],lives=lives,countdown=done);set_input(None)
   while done>=3:
    _,lives,room,done,_=step()
   continue
  if not lives:
   set_input(None)
   for _ in range(45):step()
   s.command(f'SCREENSHOT {out}/gameover-{restarts}.png');record('natural_gameover',frame=index)
   if not a.longplay:break
   set_input(None,True);step();set_input(None,False);step();restarts+=1
   record('natural_restart',frame=index,restarts=restarts);last_room=None
   continue
  pos,npcs,key,keypos=observe();actors=[tuple(n[:2]) for n in npcs if n[2]==255];shot,pressed=peek(s,[0x84,0x83]);near=min((max(abs(pos[0]-x),abs(pos[1]-y)) for x,y in actors),default=100)
  if exits>=a.exits and not a.longplay:
   # Intentional controller-only life-loss demonstration. Wake hunt with a
   # leftward shot, then route toward a visible living android. No RAM writes.
   if not peek(s,[0x88])[0]:
    set_input('LEFT',True);step();set_input(None);step();continue
   if actors:
    goals=set(actors)&legal[room]
    trail=route(room,pos,goals,[],0) if goals else []
    set_input(trail[0] if trail else None);step();continue
   set_input(None);step();continue
  if room!=last_room:
   record('room_entry',frame=index,room=MAPS[room],edge='bottom' if room&1 else 'top',lives=lives);s.command(f'SCREENSHOT {out}/entry-{exits}-{deaths}.png');last_room=room
  # An existing shot does not require the player to stand still. Escape threats
  # and continue towards the key while the projectile travels.
  # Closest living actor, tie by stable public position (not internal carrier).
  ordered=sorted([q for q in npcs if q[2]==255],key=lambda q:(max(abs(q[0]-pos[0]),abs(q[1]-pos[1])),q[0],q[1]))
  target=ordered[0] if ordered else (0,0,0);shoot=None
  record("decision",frame=index,player=pos,target=target if key==0 and ordered else None,key=key,nearest=near)
  if not shot and not pressed:
   if key==0 and target[2]==255:shoot=aim_for(maps[room],pos,target)
   if shoot is None and near<24:
    for t in sorted([q for q in npcs if q[2]==255],key=lambda q:max(abs(q[0]-pos[0]),abs(q[1]-pos[1]))):
     shoot=aim_for(maps[room],pos,t)
     if shoot:break
  if shoot:
   record("fire_decision",frame=index,aim=shoot,nearest=target,key=key)
   set_input(shoot,True);step();set_input(None,False);step();continue
  if key==2:
   y=159 if room&1 else 8;goals={(x,y) for x in range(64,89)}
   if pos in goals:
    set_input('DOWN' if room&1 else 'UP');
    for _ in range(10):
     _,li,_,dn,_=step()
     if dn or not li:break
    continue
  elif key==1:goals={q for q in legal[room] if abs(q[0]-keypos[0])<=7 and abs(q[1]-keypos[1])<=8}
  elif key==0 and target[2]==255:goals=firing_goals(room,target)
  else:goals=set()
  trail=route(room,pos,goals,actors,11) if goals else []
  if not trail and goals:trail=route(room,pos,goals,actors,8)
  if near<13 or not trail:
   d,n=retreat(room,pos,actors)
  else:
   d=trail[0];n=min(7,next((i for i,x in enumerate(trail) if x!=d),len(trail)))
  set_input(d)
  for _ in range(n):
   _,li,_,dn,_=step()
   if dn or not li:break
 lo,hi,lives=peek(s,[0xaa,0xab,0xac]);record('finish',frames=index,active=active,restarts=restarts,exits=exits,deaths=deaths,score=lo+256*hi,lives=lives,scanlines=dict(counts))
if video:video.stdin.close();assert video.wait()==0
assert exits>=1 and (not a.longplay or index>=a.limit),(exits,deaths,lives,index) # preserve actual natural outcome, no claim of forced completion
