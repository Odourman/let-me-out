"""Replay exact controller trace and then deliberately lose lives by physical contact.
Record raw viewport video and actual input timestamps. No POKE in this script.
"""
import argparse,hashlib,json,re,subprocess
from pathlib import Path
from time import monotonic
from collections import Counter,deque
from capture import BIN,Session,record
from door_trial import controller
from replay import peek
from prove_progression import DIRECTIONS,read_state,walkable,SHAPES
from aperture_audit import native_picture,TV
from pixels import PLAYER,WHITE,YELLOW,BROWN,colored,expected_mask
from audit import KEY,GOLD
from map_bank import load_maps,MAPS
from build import ROOT,HERE
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('input_log',type=Path);p.add_argument('out',type=Path);p.add_argument('--no-video',action='store_true');a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);out=a.out.resolve();rom=a.rom.resolve();maps=list(load_maps(ROOT,HERE).values());legal=[{(x,y) for y in range(8,160) for x in range(153) if walkable(rows,(x,y))} for rows in maps];walls=[{(x,y+13) for y in range(8,168) for x in range(160) if rows[y//8][x//4]=='#'} for rows in maps];record('identity',rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),input_sha256=hashlib.sha256(a.input_log.read_bytes()).hexdigest());index=0;counts=Counter();prior=None;current=[0]*5;max_absent=[0]*5;totals=[Counter() for _ in range(5)];keytot=Counter();pixel=Counter();last_room=None;last_lives=None;prior_mode=None;captured=0;replay_states=[];event_list=[];phase_count=Counter();moves=[0]*5;active=0;replay_end=None
video=None
if not a.no_video:video=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','160x214','-r','60000/1001','-i','-','-vf','scale=640:480:flags=neighbor,setsar=1','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',str(out/'gameplay-silent.mp4')],stdin=subprocess.PIPE)

def gait(shape,phase):
 m=list(shape)
 if phase:
  m[-2],m[-1]=m[-1],m[-2]
  if m==list(shape):m[-1]^=0x18
 return m
with Session([str(BIN),'HEADLESS',str(rom)],'polish-video-natural',session_limit=720) as s:
 s.receive(monotonic()+30)
 def send(cmd):
  # The debugger advances each input event by a real TIA CPU cycle; read it.
  tv=s.command('TV').decode();m=re.search(r'FR=(\d+) SL=(\d+) CL=(-?\d+)',tv);assert m,tv
  event_list.append((cmd,*map(int,m.groups())))
  s.command(cmd)
 def direction(d,fire=False):
  for name in DIRECTIONS:send('STICK LEFT NO'+name)
  if d:send('STICK LEFT '+d)
  send('STICK LEFT FIRE' if fire else 'STICK LEFT NOFIRE')
 def step():
  global index,prior,last_room,last_lives,prior_mode,captured,active
  s.command('STEP FRAME');index+=1;old=prior;prior=peek(s,range(0x80,0xbb));b=TV.fullmatch(s.command('TV FRAME').decode());assert b
  total=int(b[3]);counts[total]+=1
  # Keep the first frame and invalid frames, not a beautified selected reel.
  img=out/'capture.png';s.command(f'SCREENSHOT {img}');rgb=native_picture(img,(int(b[1]),int(b[2])))
  if video:video.stdin.write(bytes(c for px in rgb for c in px));captured+=1
  if total!=262 and index>1:
   (out/f'bad-{index}.png').write_bytes(img.read_bytes());record('bad_raster',frame=index,scanlines=total)
  if old is None:return
  def v(addr):return old[addr-0x80]
  room=v(0xba);lives=v(0xac);mode=v(0xa9);is_active=mode<128 and lives>0 and v(0xb3)==0 and room<4
  if not is_active or room!=last_room or (last_lives is not None and lives<last_lives) or total!=262:current[:]=[0]*5
  last_room=room;last_lives=lives;prior_mode=mode
  if not is_active or total!=262:return
  active+=1
  white=colored(rgb,WHITE);yellow=colored(rgb,YELLOW);gold=colored(rgb,GOLD);brown=colored(rgb,BROWN);player=expected_mask(PLAYER,v(0x80),v(0x81)+13);shot={(v(0x85),v(0x86)+13)} if v(0x84) else set();key=expected_mask(KEY,v(0xb0),v(0xb1)+13) if v(0xaf)==1 and v(0x90)%12<8 else set();death=set().union(*(expected_mask((0,0,0x24,0x18,0x3c,0x18,0x24,0,0) if v(0xa0+i)>=13 else (0,0x42,0x24,0x18,0xa5,0x18,0x24,0x42,0),v(0x91+i),v(0x96+i)+13) for i in range(5) if 0<v(0xa0+i)<255));masks={i:expected_mask(gait(SHAPES[(v(0x9b+i)>>2)&3],bool(v(0x9b+i)&16)),v(0x91+i),v(0x96+i)+13) for i in range(5) if v(0xa0+i)==255}
  result=[]
  for i in range(5):
   if i not in masks:current[i]=0;continue
   m=masks[i];exclusive=m-set().union(*(q for j,q in masks.items() if j!=i),death,player,shot,key);visible=len(m&white);totals[i]['living']+=1
   if not exclusive:totals[i]['fully_overlapped']+=1;current[i]=0
   elif visible==0:
    totals[i]['absent']+=1;current[i]+=1;max_absent[i]=max(max_absent[i],current[i])
   else:current[i]=0
   if visible==len(m):totals[i]['full']+=1;phase_count[f'{(v(0x9b+i)>>2)&3}:{int(bool(v(0x9b+i)&16))}']+=1
   elif visible:totals[i]['partial']+=1
   result.append([i,visible,len(m),len(exclusive&white),len(exclusive)])
   if prior[0x3a]==room and prior[0x33]==0 and prior[0x20+i]==255:moves[i]+=abs(prior[0x11+i]-v(0x91+i))+abs(prior[0x16+i]-v(0x96+i))
  if key:
   k=key-player-shot;keytot['lit']+=1;keytot['full']+=int(key<=gold);keytot['exclusive_full']+=int(k<=gold);keytot['overlap']+=int(k!=key)
   if not k<=gold:(out/f'key-miss-{index}.png').write_bytes(img.read_bytes())
  if v(0xaf)==1 and not key:keytot['off']+=1
  pixel['extra_white']+=len(white-set().union(*masks.values(),death));pixel['player_missing']+=len(player-yellow);pixel['extra_yellow']+=len(yellow-player-shot);pixel['shot_expected']+=len(shot-player);pixel['shot_visible']+=len((shot-player)&yellow);pixel['pf_missing']+=len(walls[room]-brown)
  record('pixel_frame',index=index,room=room,life=lives,level=mode,score=v(0xaa)+v(0xab)*256,npc=result,key_expected=len(key),key_visible=len(key&gold),key_exclusive=len(key-player-shot),player_missing=len(player-yellow),shot_visible=len(shot&yellow),scanlines=total)
 # Playback exact original controller log. No developer input in replay part.
 for line in a.input_log.open():
  if not line.startswith('{'):continue
  row=json.loads(line)
  if row.get('event')!='tx':continue
  cmd=bytes.fromhex(row['hex']).decode().rstrip('\x04')
  if cmd.startswith('STICK LEFT '):send(cmd)
  elif cmd=='STEP FRAME':step()
 replay_end=peek(s,[0xaa,0xab,0xac,0xa9,0xba,0xb3,0xc8,0xcf,0xd6]);record('replay_end',index=index,ram=replay_end,score=replay_end[0]+256*replay_end[1]);assert replay_end[:3]==[69,6,5],replay_end
 # Intentional defeat is a separate natural gameplay phase, not a fixture.
 direction(None,False);step();loss=0;previous_lives=peek(s,[0xac])[0]
 for _ in range(1800):
  mode,life,room,done=peek(s,[0xa9,0xac,0xba,0xb3]);
  if life<previous_lives:loss+=previous_lives-life;record('natural_death',index=index,lives=life,room=room);previous_lives=life
  if not life:break
  if done:direction(None);step();continue
  pos,npcs,carrier,key,keypos,unlocked,done=read_state(s);pos=tuple(pos);live=[q for q in npcs if q[2]==255]
  # Fire once to start hunt, then approach an actual live actor using
  # the shortest legal cardinal route. Never write game RAM.
  if not peek(s,[0x88])[0]:direction(None,True);step();direction(None);step();continue
  targets={q for q in legal[room] if any(abs(q[0]-x)<=7 and abs(q[1]-y)<=8 for x,y,_ in live)};q=deque([pos]);paths={pos:None};end=None
  while q:
   v=q.popleft()
   if v in targets:end=v;break
   for d,(dx,dy) in DIRECTIONS.items():
    n=v[0]+dx,v[1]+dy
    if n in legal[room] and n not in paths:paths[n]=(v,d);q.append(n)
  trail=[]
  while end is not None and paths[end]:end,d=paths[end];trail.append(d)
  trail.reverse();d=trail[0] if trail else None;direction(d)
  for j in range(min(9,next((i for i,x in enumerate(trail) if x!=d),len(trail))) if trail else 1):
   step()
   if peek(s,[0xb3])[0]:break
 assert peek(s,[0xac])==[0]
 direction(None)
 for _ in range(90):step()
 (out/'natural-gameover.png').write_bytes((out/'capture.png').read_bytes());record('gameover',index=index,ram=peek(s,[0xaa,0xab,0xac,0xc8,0xcf,0xd6]))
 direction(None,True);step();direction(None)
 for _ in range(30):step()
 final=peek(s,[0xaa,0xab,0xac,0xa9,0xba,0xc8,0xcf,0xd6]);assert final[:4]==[0,0,3,0],final
 (out/'natural-restart.png').write_bytes((out/'capture.png').read_bytes());record('video_summary',frames=index,captured=captured,active=active,scanlines=dict(counts),absent_max=max_absent,npc=[dict(x) for x in totals],gait_full=dict(phase_count),movement=moves,key=dict(keytot),pixels=dict(pixel),lost_lives=loss,final=final,replay_end=replay_end)
# Preserve exact timestamps for native audio replay. Input events are debugger
# observed, no made-up state or video digests; native replay digest separate.
(out/'controller-events.json').write_text(json.dumps(event_list))
with (out/'polish.playback').open('w') as f:
 f.write('gopher2600playback\n1.2\n'+str(rom)+'\n'+hashlib.sha1(rom.read_bytes()).hexdigest()+'\nNTSC\n')
 for cmd,fr,sl,cl in event_list:
  c=cmd.split()[-1];val=not c.startswith('NO');ev=(c if val else c[2:]).title();f.write(f'Left, {ev}, {str(val).lower()}, {fr}, {sl}, {cl}, -\n')
 f.write(f'Panel, PanelPowerOff, , {index}, 0, -68, -\n')
if video:video.stdin.close();assert video.wait()==0
