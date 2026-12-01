"""Controller-only continuous pixel visibility; replay or seeded play styles.
No POKE. Snapshot uses previous-frame RAM because the visible raster precedes
overscan game update. Per-actor absence requires nonempty exclusive pixels;
actual pixel overlap, death, reset and invalid raster break a run.
"""
import argparse,json,hashlib,random,subprocess
from pathlib import Path
from time import monotonic
from collections import Counter
from capture import BIN,Session,record
from aperture_audit import native_picture,TV
from audit import KEY
from pixels import PLAYER,WHITE,YELLOW,colored,expected_mask
from prove_progression import SHAPES
from replay import peek
from door_trial import controller
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('out',type=Path);p.add_argument('--inputs',type=Path);p.add_argument('--style',choices=('aggressive','patient','evasive'));p.add_argument('--seed',type=int,default=403);p.add_argument('--frames',type=int,default=720);p.add_argument('--video',action='store_true');p.add_argument('--y-offset',type=int,default=15);a=p.parse_args();assert bool(a.inputs)!=bool(a.style);a.out.mkdir(parents=True,exist_ok=False);out=a.out.resolve()
record('identity',rom_sha256=hashlib.sha256(a.rom.read_bytes()).hexdigest(),input_sha256=hashlib.sha256(a.inputs.read_bytes()).hexdigest() if a.inputs else None,style=a.style,seed=a.seed)
rng=random.Random(a.seed);prior=None;index=0;current=[0]*5;longest=[0]*5;totals=[Counter() for _ in range(5)];hist=Counter();invalid=[];segments=[];start=[None]*5;last_room=None;last_lives=None
video=None
if a.video:video=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','160x214','-r','60000/1001','-i','-','-vf','scale=640:856:flags=neighbor,setsar=1','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',str(out/'gameplay-raw-silent.mp4')],stdin=subprocess.PIPE)
def endrun(i):
 if current[i]:segments.append({'actor':i,'start':start[i],'length':current[i],'room':last_room});current[i]=0;start[i]=None
with Session([str(BIN),'HEADLESS',str(a.rom.resolve())],'continuous-visibility',session_limit=720) as s:
 s.receive(monotonic()+30)
 def step():
  global prior,index,last_room,last_lives
  s.command('STEP FRAME');index+=1;state=prior;prior=peek(s,range(0x80,0xbb))
  if state is None or index<24:return
  def v(addr):return state[addr-0x80]
  room=v(0xba);lives=v(0xac)
  if room!=last_room or (last_lives is not None and lives<last_lives):
   for i in range(5):endrun(i)
  last_room=room;last_lives=lives
  b=TV.fullmatch(s.command('TV FRAME').decode());assert b
  total=int(b[3]);hist[total]+=1
  if total!=262:
   invalid.append(index)
   for i in range(5):endrun(i)
   record('bad_raster',frame=index,scanlines=total);return
  img=out/f'{index:04d}.png';s.command(f'SCREENSHOT {img}');rgb=native_picture(img,(int(b[1]),int(b[2])))
  if video:video.stdin.write(bytes(c for px in rgb for c in px))
  white=colored(rgb,WHITE);yellow=colored(rgb,YELLOW);player=expected_mask(PLAYER,v(0x80),v(0x81)+a.y_offset);shot={(v(0x85),v(0x86)+a.y_offset)} if v(0x84) else set();key=expected_mask(KEY,v(0xb0),v(0xb1)+a.y_offset) if (v(0xaf)&127)==1 and v(0x90)%12<8 else set();death=set().union(*(expected_mask((0,0x42,0x24,0x18,0xa5,0x18,0x24,0x42,0),v(0x91+i),v(0x96+i)+a.y_offset) for i in range(5) if 0<v(0xa0+i)<255));masks={i:expected_mask(SHAPES[(v(0x9b+i)>>2)&3],v(0x91+i),v(0x96+i)+a.y_offset) for i in range(5) if v(0xa0+i)==255}
  result=[]
  for i in range(5):
   if i not in masks:endrun(i);continue
   m=masks[i];exclusive=m-set().union(*(q for j,q in masks.items() if j!=i),death,player,shot,key);visible=len(m&white);exvisible=len(exclusive&white);totals[i]['living']+=1
   if not exclusive:totals[i]['fully_overlapped']+=1;endrun(i)
   elif visible==0:
    totals[i]['absent']+=1
    if not current[i]:start[i]=index
    current[i]+=1;longest[i]=max(longest[i],current[i])
   else:
    endrun(i)
    if exvisible==0:totals[i]['ownership_ambiguous']+=1
   if visible==len(m):totals[i]['full']+=1
   result.append([i,visible,len(m),exvisible,len(exclusive)])
  record('visibility',frame=index,room=room,lives=lives,npc=result,extra_white=len(white-set().union(*masks.values(),death)),player_missing=len(player-yellow),scanlines=total)
 if a.inputs:
  for line in a.inputs.open():
   if not line.startswith('{'):continue
   row=json.loads(line)
   if row.get('event')!='tx':continue
   cmd=bytes.fromhex(row['hex']).decode().rstrip('\x04')
   if cmd.startswith('STICK LEFT '):s.command(cmd)
   elif cmd=='STEP FRAME':step()
 else:
  for f in range(a.frames):
   if f%9==0:
    direction=rng.choice(['LEFT','RIGHT','UP','DOWN',None]);controller(s,direction)
    fire=a.style=='aggressive' and rng.random()<.66 or a.style=='evasive' and rng.random()<.25 or a.style=='patient' and f>240 and rng.random()<.12
    s.command('STICK LEFT FIRE' if fire else 'STICK LEFT NOFIRE')
   if f%9==2:s.command('STICK LEFT NOFIRE')
   step()
 for i in range(5):endrun(i)
 lo,hi,lives,room,done=peek(s,[0xaa,0xab,0xac,0xba,0xb3]);record('visibility_summary',frames=index,hist=dict(hist),bad_raster=invalid,longest_absent=longest,actors=[dict(t) for t in totals],longest_segments=sorted(segments,key=lambda r:r['length'],reverse=True)[:20],score=lo+hi*256,lives=lives,room=room,done=done)
if video:video.stdin.close();assert video.wait()==0
