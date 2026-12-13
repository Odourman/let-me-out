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
from pixels import WHITE,expected_mask
import re
# Transport suppressed only; high-level events and pin readbacks kept.
capture.record=lambda *args,**kwargs:None
from prove_progression import walkable,aim_for,DIRECTIONS
from door_trial import controller
from replay import peek
from map_bank import load_maps,MAPS
from build import ROOT,HERE
from aperture_audit import native_picture,TV
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('out',type=Path);p.add_argument('--exits',type=int,default=10);p.add_argument('--limit',type=int,default=14000);p.add_argument('--seed',type=int,default=1);p.add_argument('--policy',choices=['original','cautious'],default='original');p.add_argument('--menu-wait',type=int,default=24);p.add_argument('--video',action='store_true');p.add_argument('--exit-test',action='store_true');p.add_argument('--longplay',action='store_true');a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);out=a.out.resolve()
record('identity',sha256=hashlib.sha256(a.rom.read_bytes()).hexdigest(),seed=a.seed,menu_wait=a.menu_wait,controller_only=True,policy="nearest-chebyshev-key-blind-v1" if a.policy=="original" else "nearest-chebyshev-cautious-v1",observation="read-only public-equivalent positions; no carrier/RNG; dropped key coordinates only")
rng=random.Random(a.seed);maps=list(load_maps(ROOT,HERE).values());legal=[{(x,y) for y in range(8,160) for x in range(153) if walkable(rows,(x,y))} for rows in maps];index=0;counts=Counter();exits=0;deaths=0;active=0;restarts=0;direction=None;firing=False;last_room=None;last_lives=None
video=None
if a.video:video=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','160x214','-r','60000/1001','-i','-','-vf','scale=640:480:flags=neighbor,setsar=1','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',str(out/'gameplay-silent.mp4')],stdin=subprocess.PIPE)
# Read-only score and public-event observations, never used for controller decisions.
FONT=[x.split() for x in ['111 101 101 101 111','010 110 010 010 111','111 001 111 100 111','111 001 111 001 111','101 101 111 001 001','111 100 111 001 111','111 100 111 101 111','111 001 010 010 010','111 101 111 101 111','111 101 111 001 111']]
import os
XV=int(os.environ.get("LMO_XV","0"))
SCOREFLOOR=int(os.environ.get("LMO_SCOREFLOOR","0"))
def decimal(q):
 assert all((x&15)<10 and x>>4<10 for x in q),q
 return sum(((x>>4)*10+(x&15))*100**i for i,x in enumerate(q))
def score_state(s):
 q=peek(s,[0xaa,0xab,0xe0,0xe1,0xe2,0xe3,0xac,0xc8,0xcf,0xd6,0xaf,0xb3,*range(0xa0,0xa5),0xa9,0xf7,0xc7])
 if SCOREFLOOR:
  visible=decimal(q[2:5]) if q[17]>=128 or not q[6] or q[11]!=0 else decimal([q[16],q[18],q[19]])
  assert decimal(q[2:5])==q[0]+256*q[1],q
 elif not XV: visible=decimal(q[2:5])+decimal([q[16]])
 elif q[17]>=128 or not q[6] or q[11]!=0: visible=decimal(q[2:5])
 else:
  offset=decimal([q[16],q[18],q[19]])
  if q[19]>=128:offset-=1000000
  visible=decimal(q[2:5])+offset
 return dict(S=q[0]+256*q[1],P=visible,G=q[5],lives=q[6],best=decimal(q[7:10]),key=q[10],done=q[11],life=q[12:16],preview=q[16],mode=q[17])
def verify_score(q,before):
 if SCOREFLOOR:
  assert 0<=q['P']<=65535 and q['best']>=q['S'] and q['G']>=q['S']//500,q
  if before['mode']>=128 or before['done']!=0 or not before['lives']:
   assert q['P']==q['S'],(before,q)
  elif q['done']>=3 or q['lives']<before['lives']:
   assert q['P']==q['S']==before['S'],(before,q)
  else:
   expected=before['P']
   for old,new in zip(before['life'],q['life']):
    if old>=128 and new<128: expected=max(0,expected-60)
   if before['key']==1 and q['key']==2: expected=min(65535,expected+120)
   if q['done']==1: expected=min(65535,expected+120)
   assert q['P']==expected,(before,q,expected)
   assert q['S']==(expected if q['done']==1 else before['S']),(before,q)
  return
 if q['mode']<128 and q['lives']>0 and q['done']==0:
  R=120*int(q['key']==2)-60*sum(x<128 for x in q['life'])
  expect=max(0,min(65535,q['S']+R)) if XV else min(65535,q['S']+max(0,R))
  assert q['P']==expect,q
 elif q['mode']<128:assert q['P']==q['S'],q
 assert q['G']==q['S']//500,q
 assert q['best']>=q['S'],q
def audit_pixels(rgb,q):
 colors=Counter(rgb[190*160:])
 c=next(c for c,n in colors.most_common() if c not in ((0,0,0),(6,6,6),(199,107,33),(255,255,255),(255,255,0)))
 pix={(x,y) for y in range(190,214) for x in range(160) if rgb[y*160+x]==c}
 origin=min(y for x,y in pix);obs={(x,y-origin) for x,y in pix if x<80}
 truth={(off+4*x+z,y) for digit,off in zip(f"{q['P']:05d}",(0,16,32,48,64)) for y,r in enumerate(FONT[int(digit)]) for x,b in enumerate(r) if b=='1' for z in range(4)}
 assert obs==truth,(q,origin,len(truth-obs),len(obs-truth))
def audit_gameover(rgb,q):
 for off,value in [(60,q['S']),(117,q['best'])]:
  obs={(x,y-off) for y in range(off,off+40) for x in range(160) if rgb[y*160+x][:2]==(255,255)}
  truth={(36+16*i+4*x+z,8*y+w) for i,d in enumerate(f"{value:05d}") for y,r in enumerate(FONT[int(d)]) for x,b in enumerate(r) if b=='1' for z in range(4) for w in range(8)}
  assert obs==truth,(q,off,len(truth-obs),len(obs-truth))
rom=a.rom.read_bytes();sym={x[0]:int(x[1],16) for l in a.rom.with_name('video.sym').read_text().splitlines() if len(x:=l.split())>=2 and re.fullmatch('[0-9a-f]{4}',x[1])};masks=[rom[sym[n]-0xf000:sym[n]-0xf000+9] for n in [f'Mask{i}' for i in range(4)]+[f'Gait{i}' for i in range(4)]];sym2={x[0]:int(x[1],16) for l in a.rom.with_name('map-service.sym').read_text().splitlines() if len(x:=l.split())>=2 and re.fullmatch('[0-9a-f]{4}',x[1])};setup=rom[8192+sym2['SetupTable']-0xf000:8192+sym2['SetupTable']-0xf000+176]
vis=(out/'visibility.jsonl').open('w');streak=[0]*4;maxstreak=[0]*4;vcounts=Counter();prior=None

def ram(s):
 b=[]
 for l in s.command('RAM').decode().splitlines():
  if re.match(r'^000000[0-7]0 ',l):b.extend(int(x,16) for x in l.split('|')[0].split()[1:])
 assert len(b)==128;return b

def visibility(rgb,st,post,frame):
 global prior,streak
 active=st[41]<128 and st[44]>0 and st[51]==0
 if not active or prior!=(st[58],st[44],st[41]):streak=[0]*4
 prior=(st[58],st[44],st[41]) if active else None
 if not active:return
 white={(j%160,j//160) for j,p in enumerate(rgb) if p==WHITE};sets={i:expected_mask(masks[(st[27+i]>>2)&7],st[17+i],st[22+i]+13) for i in range(4) if st[32+i]>=128};obs=[];pairconf=0
 for i in range(4):
  if i not in sets:streak[i]=0;continue
  m=sets[i];other=set().union(*(m2 for j,m2 in sets.items() if j!=i));ex=m-other;n=len(white&m);ev=len(white&ex);cat='coincident_only' if not ex else 'absent' if not n else 'ambiguous' if not ev else 'full' if m<=white else 'partial';near=max(abs(st[17+i]-st[0]),abs(st[22+i]-st[1]))<=16
  vcounts[cat]+=1;vcounts['living']+=1;vcounts['near_absent']+=int(cat=='absent' and near);vcounts['near_total']+=near
  if cat=='absent':streak[i]+=1;maxstreak[i]=max(maxstreak[i],streak[i])
  else:streak[i]=0
  for j in sets:
   if i<j:
    x,y=st[22+i],st[22+j];pairconf+=int(setup[x]<y+9 and setup[y]<x+9);vcounts['pair_opportunities']+=1
  if post[58]==st[58] and post[44]==st[44] and post[51]==0 and post[32+i]>=128:
   delta=abs(post[17+i]-st[17+i])+abs(post[22+i]-st[22+i]);vcounts['move_steps']+=delta;vcounts['moved']+=bool(delta);vcounts['teleport']+=delta>4;vcounts['wall_violation']+=(post[17+i],post[22+i]) not in legal[post[58]]
   if delta:vcounts['toward']+=abs(post[17+i]-post[0])+abs(post[22+i]-post[1])<abs(st[17+i]-post[0])+abs(st[22+i]-post[1])
  obs.append(dict(id=i,category=cat,near=near,x=st[17+i],y=st[22+i],n=n,expected=len(m)))
 vcounts['pair_conflicts']+=pairconf;vcounts['conflict_frames']+=bool(pairconf);vcounts['all4_frames']+=len(sets)==4;vcounts['all4_full']+=len(sets)==4 and all(o['category']=='full' for o in obs);vcounts['extra_white']+=len(white-set().union(*sets.values()));vcounts['active']+=1
 vis.write(json.dumps(dict(frame=frame,room=st[58],tier=st[41],hunt=st[8],key=st[47],player=st[:2],obs=obs,pairconf=pairconf))+'\n');vis.flush()

rawram=(out/"native-ram.jsonl").open("w")
scoreaudit=(out/'score-audit.jsonl').open('w');scorecounts=Counter()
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
  before=score_state(s); st=ram(s)
  s.command('STEP FRAME');index+=1
  b=TV.fullmatch(s.command('TV FRAME').decode());assert b
  total=int(b[3]);counts[total]+=1
  assert total==262 or (index==1 and total==35),(index,total)
  mode,life,room,done=peek(s,[0xa9,0xac,0xba,0xb3]);active+=int(mode<128 and life>0 and done==0 and total==262)
  if a.video or total!=262:
   im=out/'capture.png' if total==262 else out/f'bad-{index}.png';s.command(f'SCREENSHOT {im}')
   rgb=native_picture(im,(int(b[1]),int(b[2])))
   after=score_state(s); post=ram(s)
   rawram.write(json.dumps(dict(frame=index,before=st,after=post,pins=pins,raster=total))+"\n")
   if total==262:
    visibility(rgb,st,post,index)
    verify_score(after,before)
    if before['mode']<128 and (before['lives']>0 or before['done']>=3):
     audit_pixels(rgb,before);kind='gameplay-score-pixels'
    elif before['mode']<128 and before['lives']==0:
     audit_gameover(rgb,before);kind='gameover-score-and-best-pixels'
    else:kind='ready-menu-no-score'
    scorecounts[kind]+=1
    if before['P']<after['P']:scorecounts['increase']+=1
    if before['P']>after['P']:scorecounts['decrease']+=1
    if after['G']>before['G']:scorecounts['bonus']+=after['G']-before['G']
    scoreaudit.write(json.dumps(dict(frame=index,before=before,after=after,kind=kind,pins=pins))+'\n')
   if video:video.stdin.write(bytes(c for px in rgb for c in px))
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
   if shoot is None and near<(24 if a.policy=="original" else 28):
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
  trail=route(room,pos,goals,actors,(11 if a.policy=="original" else 14)) if goals else []
  if not trail and goals:trail=route(room,pos,goals,actors,(8 if a.policy=="original" else 10))
  if near<(13 if a.policy=="original" else 16) or not trail:
   d,n=retreat(room,pos,actors)
  else:
   d=trail[0];n=min(7,next((i for i,x in enumerate(trail) if x!=d),len(trail)))
  set_input(d)
  for _ in range(n):
   _,li,_,dn,_=step()
   if dn or not li:break
 lo,hi,lives=peek(s,[0xaa,0xab,0xac]);record('finish',frames=index,active=active,restarts=restarts,exits=exits,deaths=deaths,score=lo+256*hi,lives=lives,scanlines=dict(counts))
rawram.close();vis.close();(out/"visibility-summary.json").write_text(json.dumps({"counts":dict(vcounts),"max_absence":maxstreak},indent=2));scoreaudit.close();(out/'score-audit-summary.json').write_text(json.dumps(dict(scorecounts),indent=2));print('F47_SCORE_AUDIT',dict(scorecounts),flush=True)
if video:video.stdin.close();assert video.wait()==0
assert exits>=1 and (not a.longplay or index>=a.limit),(exits,deaths,lives,index) # preserve actual natural outcome, no claim of forced completion
