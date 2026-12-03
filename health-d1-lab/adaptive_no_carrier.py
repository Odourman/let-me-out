"""Controller-only RAM-aware agent; observations are not human gameplay.
No fixture writes. Stops on actual life/room transitions; preserves all input.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'rom/fullgame'))
import argparse,hashlib,random,json,subprocess
from collections import Counter,deque
from pathlib import Path
from time import monotonic
from capture import BIN,Session,record
from prove_progression import walkable,aim_for,DIRECTIONS,frame
from door_trial import controller
from replay import peek
from map_bank import load_maps,MAPS
from build import ROOT,HERE
from aperture_audit import native_picture,TV
def read_state(s):
 # Deliberately never read Carrier ($ae). Target nearest live individual.
 a=peek(s,[0x80,0x81,*range(0x91,0xa5),0xaf,0xb0,0xb1,0xb2,0xb3])
 pos=a[:2];npcs=[[a[2+i],a[7+i],a[17+i]] for i in range(5)]
 live=[i for i,n in enumerate(npcs) if n[2]==255]
 target=min(live,key=lambda i:max(abs(pos[0]-npcs[i][0]),abs(pos[1]-npcs[i][1]))) if live else 0
 return pos,npcs,target,a[22],a[23:25],a[25],a[26]
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('out',type=Path);p.add_argument('--exits',type=int,default=10);p.add_argument('--limit',type=int,default=14000);p.add_argument('--seed',type=int,default=1);p.add_argument('--video',action='store_true');a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);out=a.out.resolve()
record('identity',sha256=hashlib.sha256(a.rom.read_bytes()).hexdigest(),seed=a.seed,controller_only=True,carrier_peek=False)
rng=random.Random(a.seed);maps=list(load_maps(ROOT,HERE).values());legal=[{(x,y) for y in range(8,160) for x in range(153) if walkable(rows,(x,y))} for rows in maps];index=0;counts=Counter();exits=0;deaths=0;active=0;direction=None;firing=False;last_room=None;last_lives=None
video=None
if a.video:video=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','160x214','-r','60000/1001','-i','-','-vf','scale=640:480:flags=neighbor,setsar=1','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',str(out/'gameplay-silent.mp4')],stdin=subprocess.PIPE)
with Session([str(BIN),'HEADLESS',str(a.rom.resolve())],'polish-adaptive',session_limit=720) as s:
 s.receive(monotonic()+30)
 def set_input(d,fire=False):
  global direction,firing
  if d!=direction:controller(s,d);direction=d
  if fire!=firing:s.command('STICK LEFT FIRE' if fire else 'STICK LEFT NOFIRE');firing=fire
 def step():
  global index,active
  s.command('STEP FRAME');index+=1
  b=TV.fullmatch(s.command('TV FRAME').decode());assert b
  total=int(b[3]);counts[total]+=1
  mode,life,room,done=peek(s,[0xa9,0xac,0xba,0xb3]);active+=int(mode<128 and life>0 and done==0 and total==262)
  if index>=24 and (a.video or total!=262):
   im=out/'capture.png' if total==262 else out/f'bad-{index}.png';s.command(f'SCREENSHOT {im}')
   if video:video.stdin.write(bytes(c for px in native_picture(im,(int(b[1]),int(b[2]))) for c in px))
  return mode,life,room,done,total
 for _ in range(24):step()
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
 def firing_goals(room,target):
  cx,cy,_=target;free=legal[room];rows=maps[room];result=set()
  # Candidate origins only on the four cardinal rays of the target hitbox.
  for x in range(max(0,cx-72),min(153,cx+73)):
   for y in range(max(8,cy-3),min(160,cy+4)):
    if (x,y) in free and aim_for(rows,(x,y),target):result.add((x,y))
  for y in range(max(8,cy-72),min(160,cy+73)):
   for x in range(max(0,cx-2),min(153,cx+4)):
    if (x,y) in free and aim_for(rows,(x,y),target):result.add((x,y))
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
   if exits>=a.exits:break
   continue
  if done==2:
   deaths+=1;record('death',frame=index,room=MAPS[room],lives=lives);set_input(None);step()
  if not lives:
   for _ in range(12):step()
   s.command(f'SCREENSHOT {out}/gameover.png');record('natural_gameover',frame=index);break
  pos,npcs,carrier,key,keypos,unlocked,done=read_state(s);pos=tuple(pos);actors=[tuple(n[:2]) for n in npcs if n[2]==255];shot,pressed=peek(s,[0x84,0x83]);near=min((max(abs(pos[0]-x),abs(pos[1]-y)) for x,y in actors),default=100)
  if room!=last_room:
   record('room_entry',frame=index,room=MAPS[room],edge='bottom' if room&1 else 'top',lives=lives,target_id=carrier);s.command(f'SCREENSHOT {out}/entry-{exits}-{deaths}.png');last_room=room
  # An existing shot does not require the player to stand still. Escape threats
  # and continue towards the key while the projectile travels.
  target=npcs[carrier];shoot=None
  if not shot and not pressed:
   if key==0 and target[2]==255:shoot=aim_for(maps[room],pos,target)
   if shoot is None and near<24:
    for t in sorted([q for q in npcs if q[2]==255],key=lambda q:max(abs(q[0]-pos[0]),abs(q[1]-pos[1]))):
     shoot=aim_for(maps[room],pos,t)
     if shoot:break
  if shoot:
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
 lo,hi,lives=peek(s,[0xaa,0xab,0xac]);record('finish',frames=index,active=active,exits=exits,deaths=deaths,score=lo+256*hi,lives=lives,scanlines=dict(counts))
if video:video.stdin.close();assert video.wait()==0
