#!/usr/bin/env python3
"""Independent natural, controller-only F466D score/progression agent.
No RAM writes. Cache BFS goals; choose firing based on independent raw-map ray oracle.
Outcome must be tested from cold boot. Agent is not a human skill metric.
"""
import sys,json,time,re,hashlib,collections,random,heapq,os
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'src/tree/rom/fullgame'))
import capture
capture.record=lambda *a,**k:None
from capture import Session
from map_bank import load_maps
from build import ROOT,HERE
ROM=(Path(__file__).resolve().parents[1]/'rom/let-me-out.bin');G=R/'evidence/qualify/gopher-stock'
DIRECTION={0:(),1:('UP',),2:('DOWN',),3:('LEFT',),4:('RIGHT',),5:('LEFT','UP'),6:('RIGHT','UP'),7:('LEFT','DOWN'),8:('RIGHT','DOWN')}
DX=[0,0,0,-1,1,-1,1,-1,1];DY=[0,-1,1,0,0,-1,-1,1,1]
SEED=int(os.environ.get('LMO_AGENT_SEED','91049242'));FRAMES=int(os.environ.get('LMO_AGENT_FRAMES','1300'));START_DELAY=int(os.environ.get('LMO_START_DELAY','24'))
rng=random.Random(SEED)
maps=list(load_maps(ROOT,HERE).values());assert len(maps)==4
legal=[]
for room,rows in enumerate(maps):
 mask=[False]*(160*176)
 for y in range(8,160):
  for x in range(0,153):
   ok=True
   for yy in (y,y+4,y+8):
    for xx in (x,x+3,x+7):
     if rows[yy//8][xx//4]=='#':ok=False;break
    if not ok:break
   mask[y*160+x]=ok
 legal.append(mask)
def clear(room,x,y):return room in range(4) and 0<=x<160 and 0<=y<176 and maps[room][y//8][x//4]=='.'
def walk(room,x,y):return 0<=room<4 and 0<=x<160 and 0<=y<176 and legal[room][y*160+x]
def shoot_dir(room,x,y,actors):
 offsets=[(0,0),(6,0),(6,8),(0,2),(7,2),(0,2),(7,0),(0,8),(7,8)]
 best=None
 for d in range(1,9):
  mx,my=offsets[d];px,py=x+mx,y+my
  for t in range(0,120):
   px+=DX[d];py+=DY[d]
   if not clear(room,px,py):break
   for i,(ax,ay) in enumerate(actors):
    if ax<=px<ax+8 and ay<=py<ay+9 and t>=7:
     priority=(t, i)
     if best is None or priority<best[:2]:best=(t,i,d)
     break
   if best is not None and best[0]==t:break
 return None if best is None else best[2]
def navigate(room,start,goals,avoid):
 x,y=start
 if not walk(room,x,y):return 0
 # A* to nearest of several candidate anchors; choose low-cost legal cardinal route.
 def dist(x,y):return min(abs(x-gx)+abs(y-gy) for gx,gy in goals)
 frontier=[(dist(x,y),0,x,y,0)];seen={(x,y):0};nodes=0
 while frontier and nodes<25000:
  _,cost,cx,cy,first=heapq.heappop(frontier);nodes+=1
  if (cx,cy) in goals or dist(cx,cy)<=2:return first
  for d in (1,2,3,4):
   nx,ny=cx+DX[d],cy+DY[d]
   if not walk(room,nx,ny):continue
   penalty=sum(6 for ax,ay in avoid if max(abs(nx-ax),abs(ny-ay))<14)
   nc=cost+1+penalty
   if nc>=seen.get((nx,ny),10**9):continue
   seen[(nx,ny)]=nc
   heapq.heappush(frontier,(nc+dist(nx,ny),nc,nx,ny,d if first==0 else first))
 return 0

def ram(s):
 out=[]
 for l in s.command('RAM').decode().splitlines():
  if re.match(r'^000000[0-7]0 ',l):out.extend(int(x,16) for x in l.split('|')[0].split()[1:])
 assert len(out)==128;return out[:120]
def input_(s,dir,fire,reset=False,old=None):
 buttons=tuple(sorted(DIRECTION[dir]+(('FIRE',) if fire else ())))
 ctrl=(buttons,reset)
 if old==ctrl:return ctrl
 for b in ('LEFT','RIGHT','UP','DOWN','FIRE'):s.command('STICK LEFT NO'+b)
 for b in buttons:s.command('STICK LEFT '+b)
 s.command('PANEL HOLD RESET' if reset else 'PANEL RELEASE RESET')
 return ctrl
result=[];events=[];lastframe=None;old_ctrl=None;lastroom=0;lastscore=0;roomchanges=0;firehold=0;dir_hold=0;last_direction=0;last_pos=None;stuck=0;lastgoal=None
with Session([str(G),'HEADLESS',str(ROM)],'independent-natural-progress',session_limit=720) as s:
 s.receive(time.monotonic()+35)
 for _ in range(START_DELAY):s.command('STEP FRAME')
 old_ctrl=input_(s,0,True,None)
 s.command('STEP FRAME');old_ctrl=input_(s,0,False,old=old_ctrl)
 q=ram(s)
 for n in range(1,FRAMES+1):
  px,py=q[0],q[1];room=q[58];mode=q[41];lives=q[44]
  if mode>=128 or lives==0:
   direction,fire=0,(n%29)==0
  else:
   if room not in range(4):raise AssertionError(('illegal room',room))
   if last_pos==(px,py):stuck+=1
   else:stuck=0
   last_pos=(px,py)
   actors=[(q[17+i],q[22+i]) for i in range(4) if q[32+i]&128]
   key=q[47]&127
   if key==2:
    ty=8 if room%2==0 else 159
    if 64<=px<=88 and (py<=ty+2 if ty==8 else py>=ty-2):
     direction=1 if ty==8 else 2
    else:
     g=('door',room,ty)
     if n%8==0 or stuck>12 or g!=lastgoal:
      last_direction=navigate(room,(px,py),{(x,ty) for x in range(64,89)},actors)
      lastgoal=g
     direction=last_direction
    fire=False
   elif key==1:
    kx,ky=q[48],q[49]
    goals={(x,y) for y in range(max(8,ky-4),min(160,ky+5)) for x in range(max(0,kx-5),min(153,kx+6)) if walk(room,x,y)}
    g=('key',room,kx,ky)
    if n%8==0 or stuck>12 or g!=lastgoal:
     last_direction=navigate(room,(px,py),goals or {(kx,ky)},actors)
     lastgoal=g
    direction=last_direction
    fire=False
   elif actors:
    # Priority: stop killing others as soon as the carrier is gone, retain survivors.
    dying=any(0<life<128 for life in q[32:36])
    shot=shoot_dir(room,px,py,actors) if not dying else None
    if shot and (n%13<=9):direction,fire=shot,True
    else:
     closest=min(actors,key=lambda a:abs(a[0]-px)+abs(a[1]-py))
     goals=set()
     for tx,ty in [closest]:
      for dx,dy in [(0,18),(0,-18),(18,0),(-18,0),(0,32),(0,-32),(32,0),(-32,0)]:
       if walk(room,tx+dx,ty+dy):goals.add((tx+dx,ty+dy))
     if n%17==0 or stuck>10 or last_direction==0 or lastgoal!=closest:
      last_direction=navigate(room,(px,py),goals or {closest},[]) or rng.randint(1,8)
      lastgoal=closest
     direction,fire=last_direction,False
   else:
    direction,fire=rng.randint(1,8),False
  old_ctrl=input_(s,direction,fire,old=old_ctrl)
  s.command('STEP FRAME');frame=s.command('TV FRAME').decode();sc=int(frame.split('total: ')[-1]);assert sc==262,(n,sc)
  prev=q;q=ram(s)
  score=q[42]+256*q[43]
  if score!=lastscore or q[58]!=room or q[44]<prev[44] or prev[47]!=q[47] or prev[4]==0 and q[4]!=0:
   event={'n':n,'room_before':room,'room_after':q[58],'x':q[0],'y':q[1],'score':score,'oldscore':lastscore,'lives':q[44],'key':q[47],'shot':q[4],'tier':q[41]}
   events.append(event)
   if score!=lastscore or room!=q[58] or prev[47]!=q[47]:print('EVENT',event,flush=True)
  lastscore=score
  if n%200==0:print('STATUS',n,'room',q[58],'player',(q[0],q[1]),'key',q[47],'score',score,'lives',q[44],'living',sum(v&128!=0 for v in q[32:36]),flush=True)
  result.append({'n':n,'input':[direction,fire],'room':q[58],'score':score,'lives':q[44],'key':q[47],'state':q})
  if q[58]!=room:
   print('PHYSICAL_ROOM_PROGRESSION',n,'score',score,'survivors_reward',score-lastscore,flush=True)
   break
summary={'seed':SEED,'start_delay':START_DELAY,'frames':len(result),'rom_sha256':hashlib.sha256(ROM.read_bytes()).hexdigest(),'final_score':lastscore,'max_score':max(r['score'] for r in result),'rooms_seen':sorted(set(r['room'] for r in result)),'room_changes':sum(result[i]['room']!=result[i-1]['room'] for i in range(1,len(result))),'events':events,'summary_states':{}}
(R/f'results/progression-{START_DELAY}.json').write_text(json.dumps(summary,indent=2));(R/f'results/progression-inputs-{START_DELAY}.json').write_text(json.dumps([r['input'] for r in result]));print('SUMMARY',json.dumps({k:v for k,v in summary.items() if k!='events'}))
