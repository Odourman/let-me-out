"""Native stationary-player pursuit fixtures; actual controller-only movement after legal RAM setup."""
import sys,json,re,random,hashlib,itertools,os
N=int(os.environ.get('LMO_NPC_COUNT','5'))
from pathlib import Path
from time import monotonic
from collections import Counter
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'rom/fullgame'))
from capture import Session,BIN,record
from replay import peek
from door_trial import controller
from map_bank import load_maps
from build import HERE,ROOT as PROJECT
from prove_progression import walkable
rom=Path(sys.argv[1]).resolve(); data=rom.read_bytes()
sy={p[0]:int(p[1],16) for l in (rom.parent/'video.sym').read_text().splitlines() if len(p:=l.split())>=2 and re.fullmatch('[0-9a-f]{4}',p[1])}
maps=list(load_maps(PROJECT,HERE).values());rng=random.Random(652702)
def setup(y):
 z=y-2
 while z>=9 and z%8 not in range(1,5):z-=1
 return max(0,z) if z>=9 else 0
def conflict(a,b):return setup(a)<b+9 and setup(b)<a+9
cases=[]
for room,g in enumerate(maps):
 legal=[(x,y) for y in range(8,160) for x in range(4,149) if walkable(g,(x,y))]
 for layout in range(2):
  for trial in range(1000):
   p=rng.choice(legal)
   if not (20<=p[0]<=130 and 25<=p[1]<=143):continue
   cand=[q for q in legal if 16<=abs(q[0]-p[0])+abs(q[1]-p[1])<=80 and (abs(q[0]-p[0])>=8 or abs(q[1]-p[1])>=9)]
   if layout==0:
    y=rng.choice(cand)[1];cand=[q for q in cand if abs(q[1]-y)<=7]
   rng.shuffle(cand);a=[]
   for q in cand:
    if all(abs(q[0]-x)>=9 or abs(q[1]-y)>=10 for x,y in a):a.append(q)
    if len(a)==5:break
   if len(a)==5:break
  else:raise RuntimeError('no fixture')
  for tier in (0,4,8):cases.append((room,tier,layout,p,a[:N]))
record('identity',sha256=hashlib.sha256(data).hexdigest(),cases=len(cases),scope='legal injected starting states; no writes within pursuit')
rows=[]
with Session([str(BIN),'HEADLESS',str(rom)],'F-pursuit',session_limit=1000) as s:
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');controller(s,None)
 for case,(room,tier,layout,p,a) in enumerate(cases):
  s.command(f'BREAK PC 0x{sy["Frame"]:04x}');s.command('RUN');s.command('CLEAR BREAKS')
  off=sy['Frame']&4095;assert bytes(peek(s,range(sy['Frame'],sy['Frame']+6))) in (data[off:off+6],data[12288+off:12288+off+6])
  d={0x80:p[0],0x81:p[1],0x82:8,0x83:0,0x84:0,0x88:1,0x90:0,0xa6:0,0xa9:tier,0xac:3,0xba:room,0xae:4,0xaf:0,0xb2:0,0xb3:0}
  if N==4:d.update({0xa4:0,0x95:0,0x9a:0,0x9f:0,0xae:3})
  for i,q in enumerate(a):d.update({0x91+i:q[0],0x96+i:q[1],0x9b+i:i%4*4,0xa0+i:255})
  for addr,v in d.items():s.command(f'POKE 0x{addr:04x} 0x{v:02x}')
  contact=None;counts=Counter();prior=a;prevquota=0;distance=[];conflicts=[];moves=0;blocked=0
  for tick in range(240):
   s.command('STEP FRAME');tv=s.command('TV FRAME').decode();n=int(re.search(r'total: (\d+)',tv)[1]);counts[n]+=1
   st=peek(s,[*range(0x91,0x9b),0xa6,0xac,0xb3]);now=list(zip(st[:N],st[5:5+N]))
   if st[11]<3 or st[12]==2:contact=tick+1;break
   assert n==262,(case,tick,n)
   for i,((x,y),(xx,yy)) in enumerate(zip(prior,now)):
    if (x,y)!=(xx,yy):
     assert (x==xx or y==yy) and 1<=abs(x-xx)+abs(y-yy)<=4,(case,tick,i,prior,now)
     assert walkable(maps[room],(xx,yy)),(case,tick,i,now)
     moves+=1
   if now==prior:blocked+=1
   prior=now
   distance.append(sum(abs(x-p[0])+abs(y-p[1]) for x,y in now)/N)
   conflicts.append(sum(conflict(y,yy) for (_,y),(_,yy) in itertools.combinations(now,2)))
   record('trajectory',case=case,tick=tick,positions=now,quota=st[10],conflicts=conflicts[-1],distance=distance[-1])
  row=dict(case=case,room=room,tier=tier,layout=layout,player=p,initial=a,contact=contact,steps=tick+1,mean_conflicts=sum(conflicts)/max(1,len(conflicts)),mean_distance=sum(distance)/max(1,len(distance)),moves=moves,blocked_frames=blocked,raster=dict(counts));rows.append(row);record('pursuit_case',**row)
record('pursuit_summary',cases=len(rows),contacts=sum(x['contact'] is not None for x in rows),mean_contact=sum(x['contact'] or 240 for x in rows)/len(rows),mean_conflicts=sum(x['mean_conflicts'] for x in rows)/len(rows),mean_distance=sum(x['mean_distance'] for x in rows)/len(rows),moves=sum(x['moves'] for x in rows),blocked_frames=sum(x['blocked_frames'] for x in rows))
