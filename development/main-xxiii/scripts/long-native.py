"""Actual controller-only Stella runs, RAM-informed route choices; no POKEs."""
from pathlib import Path
import collections,subprocess,sys,ast,os,json,hashlib,gzip
from PIL import Image
exec(Path('stella_frontend.py').read_text())
core.health_finish.argtypes=[C.c_char_p];core.health_finish(b'/dev/null')
core.retro_health_scanlines.restype=C.c_uint
core.retro_health_start_bank.argtypes=[C.c_uint16]
core.retro_health_start_bank.restype=C.c_int
assert core.retro_health_start_bank(0)==0
import random
from collections import deque
here=Path('repo/rom/fullgame').resolve()
os.environ['LMO_B_GEOMETRY']='1'
sys.path.insert(0,str(here))
from map_bank import load_maps
tree=ast.parse((here/'prove_progression.py').read_text())
nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in {'walkable','aim_for'} or isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='DIRECTIONS' for t in n.targets)]
exec(compile(ast.Module(body=nodes,type_ignores=[]),'frozen-route-primitives','exec'))
maps=list(load_maps(here.parents[1],here).values())
legal=[{(x,y) for y in range(8,160) for x in range(153) if walkable(rows,(x,y))} for rows in maps]
ctl=dict(UP=4,DOWN=5,LEFT=6,RIGHT=7)
mode='expert' if 'expert' in str(route) else 'classic'
seed=int(os.environ.get('LMO_JOY_SEED','26'))
rng=random.Random(seed)
capture_enabled=(os.environ.get('NO_CAPTURE','0')!='1')
v=None
if capture_enabled:
 v=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-threads','2','-f','rawvideo','-pix_fmt','bgr0','-s','160x228','-framerate','60','-i','-','-vf','scale=640:456:flags=neighbor,setsar=1','-c:v','libx264','-threads','2','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',str(out/'silent.mp4')],stdin=subprocess.PIPE)
events=[];stats=collections.Counter();raster=collections.Counter();previous=None;work=0;clock=0;oldpos=None;pending=[];prev_ram=None
visited=collections.Counter();last_scene=None
logs=gzip.open(out/'frames.jsonl.gz','wt')
def press(seq=()):
 global work,clock,previous,prev_ram
 keys.clear();keys.update({k:1 for k in seq})
 if os.environ.get("DEBUG_CLOCK"):print("pre",clock,flush=True)
 a=tick()
 line=core.retro_health_scanlines()
 raster[line]+=1
 if v:
  assert geometry==[160,228] and len(last)==160*228*4,(geometry,len(last))
  v.stdin.write(last)
 if line not in (262,) and clock:Image.frombytes('RGB',tuple(geometry),last,'raw','BGRX').save(out/f'raster-{clock}.png')
 logs.write(json.dumps([clock,list(seq),line,a.hex()],separators=(',',':'))+'\n')
 status=(a[0x29],a[0x2c],a[0x3a],a[0x33],a[0x2f],a[8],a[0x2a]+a[0x2b]*256)
 if status!=previous:
  events.append([clock,*status])
  if status[3]==1 and (previous is None or previous[3]!=1):stats['exit']+=1
  if status[3]==2 and (previous is None or previous[3]!=2):stats['death']+=1
  if previous and status[4]==2 and previous[4]!=2:stats['pickup']+=1
 if prev_ram:
  stats['kills']+=sum(prev_ram[0x20+j]==255 and 0<a[0x20+j]<255 for j in range(4))
  previous=status
 if not status[0]&128 and status[1] and status[3]==0:work+=1
 if prev_ram and a[4] and not prev_ram[4]:stats['shots']+=1
 prev_ram=a
 clock+=1
 return a
def path_to(room,pos,goals,actors,margin):
 if not goals:return []
 blocked={(x+dx,y+dy) for x,y in actors for dx in range(-margin,margin+1) for dy in range(-margin-1,margin+2)}
 free=legal[room];q=deque([pos]);paths={pos:None}
 for_goal=None
 while q:
  v=q.popleft()
  if v in goals:for_goal=v;break
  for d,(dx,dy) in DIRECTIONS.items():
   n=v[0]+dx,v[1]+dy
   if n in free and n not in paths and n not in blocked:
    paths[n]=(v,d);q.append(n)
 if for_goal is None:return []
 p=[]
 while paths[for_goal]:
  for_goal,d=paths[for_goal];p.append(ctl[d])
 return p[::-1]
def close_aim(rows,player,npc):
 x,y=player;cx,cy,_=npc
 for label,(dx,dy) in DIRECTIONS.items():
  for ds in range(1,73):
   bx,by=x+3+ds*dx,y+4+ds*dy
   if not (0<=bx<160 and 0<=by<176 and rows[by//8][bx//4]=="."):break
   if cx<=bx<=cx+7 and cy<=by<=cy+8:
    if ds>=4:return label
    break
 return None
def firing_goals(room,target):
 x,y,_=target;mapping=maps[room];free=legal[room]
 band={(a,b) for a in range(max(0,x-72),min(153,x+73)) for b in range(max(8,y-3),min(160,y+4))}
 band.update((a,b) for a in range(max(0,x-2),min(153,x+4)) for b in range(max(8,y-72),min(160,y+73)))
 return {p for p in (band & free) if aim_for(mapping,p,target)}
def retreat(room,pos,actors):
 best=None
 for d,(dx,dy) in DIRECTIONS.items():
  v=pos;n=0
  for i in range(7):
   z=v[0]+dx,v[1]+dy
   if z not in legal[room]:break
   v=z;n+=1
  if n:
   sep=min((max(abs(v[0]-x),abs(v[1]-y)) for x,y in actors),default=100)
   rank=sep+n*.2+rng.random()*.2
   if best is None or rank>best[0]:best=(rank,ctl[d],n)
 return [(best[1],)]*min(best[2],5) if best else [()]
for i in range(int(os.environ.get("LMO_MENU_FRAMES","85"))):
 a=press((2,) if mode=='expert' and 28<=i<=30 else ())
a=press((0,))
assert (a[0x29]&0x90)==(16 if mode=='expert' else 0),a.hex()
a=press()
while clock<count:
 c=a[0x29]
 if c&128:
  a=press()
  continue
 if a[0x2c]==0:
  pending=[]
  if not a[3] and clock%60==36:a=press((0,));stats['restarts']+=1
  else:a=press()
  continue
 if a[0x33]:
  pending=[];a=press();continue
 room=a[0x3a];pos=tuple(a[:2]);npcs=[(a[0x11+j],a[0x16+j],a[0x20+j]) for j in range(4)]
 actors=[(x,y) for x,y,h in npcs if h==255]
 near=min((max(abs(x-pos[0]),abs(y-pos[1])) for x,y in actors),default=100)
 key=a[0x2f]&127
 scene=(room,key,c&15,a[0x2c])
 if scene!=last_scene:visited.clear();last_scene=scene
 visited[pos]+=1
 stuck=visited[pos]>12
 if key==2:
  y=159 if room&1 else 8
  if (pos[1]>=y if room&1 else pos[1]<=y) and 64<=pos[0]<=88:
   pending=[];a=press((5 if room&1 else 4,));continue
 if not a[4] and not a[3]:
  ts=sorted([t for t in npcs if t[2]==255],key=lambda t:(t!=npcs[a[0x2e]&3],max(abs(t[0]-pos[0]),abs(t[1]-pos[1]))))
  if key!=0:ts=ts if near<23 else []
  d=next((d for t in ts if (d:=close_aim(maps[room],pos,t))),None)
  if d:
   pending=[];a=press((ctl[d],0));continue
 if pending and near>10 and not stuck:
  a=press(pending.pop(0));continue
 if key==2:
  goals={(x,159 if room&1 else 8) for x in range(64,89)}
 elif key==1:
  u,vv=a[0x30],a[0x31]
  goals={(x,y) for x in range(u-7,u+8) for y in range(vv-8,vv+9)}&legal[room]
 elif key==0 and npcs[a[0x2e]&3][2]==255:
  goals=firing_goals(room,npcs[a[0x2e]&3])
 else:goals=set()
 p=path_to(room,pos,goals,actors,10) if near>9 else []
 if not p:p=path_to(room,pos,goals,actors,7 if near>8 else 4)
 if (not p or stuck) and goals:
  clean=path_to(room,pos,goals,[],0)
  if clean:p=clean
 if p:pending=[(d,) for d in p[:6]]
 else:
  pending=retreat(room,pos,actors)
  if stuck:
   opts=[]
   for d,(dx,dy) in DIRECTIONS.items():
    n=(pos[0]+dx,pos[1]+dy)
    if n in legal[room]:opts.append((visited[n]+rng.random()*2,ctl[d]))
   if opts:pending=[(min(opts)[1],)]
 a=press(pending.pop(0))
 if clock%600==0:print(mode,clock,dict(stats),flush=True)
logs.close();pcm.close()
if v:
 v.stdin.close();assert v.wait()==0
 name='LET_ME_OUT_XXIII_'+mode.upper()+'.mp4'
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(out/'silent.mp4'),'-i',str(out/'probe.wav'),'-c:v','copy','-c:a','aac','-b:a','112k','-af','apad','-shortest',str(out/name)],check=True)
d=dict(mode=mode,rom_sha=hashlib.sha256(raw).hexdigest(),frames=clock,active=work,raster=dict(raster),events=events,counts=stats,pcm_samples=pcm_samples,controller_only=True,assisted_observation='reads RAM for path policy; no injected writes',seed=seed)
(out/'native.json').write_text(json.dumps(d,indent=2))
print({k:v for k,v in d.items() if k!='events'})
