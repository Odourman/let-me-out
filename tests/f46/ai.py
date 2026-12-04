"""F4.4 native Gopher directed fixtures + cold boot input traces.
No RAM-injected aim or direction on launch cases. POKE only for directed
room/actor/anchor initial conditions and in-flight collision fixtures.
"""
import argparse,hashlib,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'rom/fullgame'))
from pathlib import Path
from time import monotonic
from capture import BIN,Session,record
from replay import peek
from map_bank import load_maps
from build import ROOT,HERE
from prove_progression import walkable
p=argparse.ArgumentParser()
p.add_argument('rom',type=Path);p.add_argument('variant',type=int);p.add_argument('out',type=Path);a=p.parse_args()
a.out.mkdir(parents=True,exist_ok=False)
rom=a.rom.resolve();speed=2 if a.variant else 1
dirs={'R':(1,0,8,7,2),'L':(-1,0,4,0,2),'U':(0,-1,1,6,0),'D':(0,1,2,6,8),'RU':(1,-1,9,7,0),'RD':(1,1,10,7,8),'LU':(-1,-1,5,0,0),'LD':(-1,1,6,0,8)}
names={'R':'RIGHT','L':'LEFT','U':'UP','D':'DOWN'}
maps=list(load_maps(ROOT,HERE).values())
def solid(rows,x,y):return not(0<=x<160 and 0<=y<176) or rows[y//8][x//4]=='#'
def poke(s,data):
 for k,v in data.items():s.command(f'POKE 0x{k:04x} 0x{v:02x}')
def input_for(s,d='',fire=False,fire_first=False):
 firecmd='STICK LEFT '+('FIRE' if fire else 'NOFIRE')
 if fire_first:s.command(firecmd)
 for k,v in names.items():s.command('STICK LEFT '+('' if k in d else 'NO')+v)
 if not fire_first:s.command(firecmd)
def state(s):return peek(s,[0x80,0x81,0x82,0x83,0x84,0x85,0x86,0x87,0x88,0xba,0xac,0xb3,0xa0,0xa1,0xa2,0xa3,0xaa,0xab])
def step(s,label):
 old=state(s);s.command('STEP FRAME');new=state(s)
 tv=s.command('TV FRAME').decode();assert 'total: 262' in tv,(label,tv)
 record('f44_frame',label=label,before=old,after=new,scanlines=262)
 return new
def fixture(s,room,x,y):
 input_for(s)
 poke(s,{0xa9:0,0xba:room,0x80:x,0x81:y,0x84:0,0x88:0,0x83:0,0xaf:0,0xb2:0,0xb3:0,0xac:3,0xa0:0,0xa1:0,0xa2:0,0xa3:0,0xa4:0,0xaa:100,0xab:0})
 # Install map pointer via one real update before directed inputs.
 step(s,'fixture')


import random
from collections import deque
rng=random.Random(92646);metrics=[]
def boot(s):
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
def distance_map(free,target):
 q=deque([target]);dist={target:0}
 while q:
  x,y=q.popleft()
  for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
   n=x+dx,y+dy
   if n in free and n not in dist:dist[n]=dist[(x,y)]+1;q.append(n)
 return dist
def desired(n,p):
 dx=p[0]-n[0];dy=p[1]-n[1]
 return (0,1 if dy>=0 else -1) if abs(dy)>=abs(dx) else (1 if dx>=0 else -1,0)
with Session([str(BIN),'HEADLESS',str(rom)],'f46-wall-navigation',session_limit=1800) as s:
 boot(s)
 for room,rows in enumerate(maps):
  free={(x,y) for y in range(8,160) for x in range(4,149) if walkable(rows,(x,y))}
  f=sorted(free);cases=[];used=set()
  for _ in range(100):
   p=rng.choice(f);dist=distance_map(free,p);order=f.copy();rng.shuffle(order)
   for n in order:
    if n in used or not 30<=dist.get(n,-1)<=90:continue
    dx,dy=desired(n,p)
    if (n[0]+dx,n[1]+dy) in free:continue
    sides=[(n[0]-dy,n[1]+dx),(n[0]+dy,n[1]-dx)]
    if not any(t in free and dist.get(t,999)<dist[n] for t in sides):continue
    cases.append((n,p,dist));used.add(n);break
   if len(cases)>=8:break
  assert len(cases)==8,(room,len(cases))
  for ci,(n,p,dist) in enumerate(cases):
   fixture(s,room,*p)
   poke(s,{0xa9:0,0x91:n[0],0x96:n[1],0xa0:255,0x9b:0,0x88:1,0xa6:0,0x90:0})
   points=[n];stalls=0;reversals=0;opps=0;reached=False;old_delta=None
   for i in range(150):
    quota=peek(s,[0xa6])[0];q=step(s,'npc-pursuit');np=tuple(peek(s,[0x91,0x96]))
    if q[10]!=3:
     reached=True;break
    prev=points[-1]
    assert np in free,(room,ci,np)
    delta=np[0]-prev[0],np[1]-prev[1]
    assert abs(delta[0])+abs(delta[1])<=4 and not(delta[0] and delta[1]),(room,ci,prev,np)
    if quota!=0:assert np==prev,(quota,prev,np)
    else:
     opps+=1;stalls+=int(np==prev)
     if delta!=(0,0):
      if old_delta and delta[0]*old_delta[0]+delta[1]*old_delta[1]<0:reversals+=1
      old_delta=delta
    points.append(np)
   start=dist[n];end=dist.get(points[-1],999);best=min(dist.get(t,999) for t in points)
   row=dict(room=room,case=ci,origin=n,goal=p,opportunities=opps,stalls=stalls,reversals=reversals,initial_distance=start,end_distance=end,best_distance=best,reached=reached,points=points)
   record('npc_case',**row);metrics.append(row)
record('f46_ai_summary',variant=a.variant,cases=len(metrics),stalls=sum(x['stalls'] for x in metrics),opportunities=sum(x['opportunities'] for x in metrics),reversals=sum(x['reversals'] for x in metrics),reached=sum(x['reached'] for x in metrics),initial=sum(x['initial_distance'] for x in metrics),end=sum(x['end_distance'] for x in metrics),best=sum(x['best_distance'] for x in metrics))
