"""HEALTH native raster oracle. Stock Gopher, exact binary masks, no synthetic pixels.

Directed fixtures are injected at the video Frame entry. Replay mode only replays
controller commands; it never POKEs RAM. All PNGs have exact raw-frame hashes.
"""
import argparse,sys,json,hashlib,re,random,subprocess,os
N=int(os.environ.get('LMO_NPC_COUNT','5'))
from pathlib import Path
from collections import Counter
from time import monotonic
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'rom/fullgame'))
from capture import Session,BIN,record
from replay import peek
from aperture_audit import native_picture,TV
from pixels import WHITE,YELLOW,BROWN,colored,expected_mask
from audit import GOLD
from f43_oracle import player_mask43,P
from map_bank import load_maps
from build import HERE,ROOT as PROJECT
from prove_progression import walkable

p=argparse.ArgumentParser();p.add_argument('build',type=Path);p.add_argument('out',type=Path)
p.add_argument('--replay',type=Path);p.add_argument('--video',action='store_true');p.add_argument('--phases',type=int,default=30)
p.add_argument('--suite',choices=('broad','edge','death'),default='broad')
p.add_argument('--emulator',type=Path);p.add_argument('--pose',choices=('stand','run0','run1','fire_h','fire_up','fire_down'),default='stand');p.add_argument('--pose-limit',type=int,default=0)
a=p.parse_args();a.build=a.build.resolve();a.out=a.out.resolve();a.out.mkdir(parents=True,exist_ok=False)
rom=(a.build/'let-me-out.bin').read_bytes()
sy={q[0]:int(q[1],16) for l in (a.build/'video.sym').read_text().splitlines() if len(q:=l.split())>=2 and re.fullmatch('[0-9a-f]{4}',q[1])}
def mask(name):return list(rom[sy[name]-0xf000:sy[name]-0xf000+9])
masks=[mask('Mask'+str(i)) for i in range(4)]+[mask('Gait'+str(i)) for i in range(4)]
pm=mask('PlayerMask');deaths=[mask('DeathMask'),mask('DeathEarly')];km=mask('KeyMask')
if os.environ.get('LMO_F43')=='1':assert km==P['key'] and sum(x.bit_count() for x in km)==14
maps=list(load_maps(PROJECT,HERE).values());walls=[{(x,y+13) for y in range(8,168) for x in range(160) if rows[y//8][x//4]=='#'} for rows in maps]
summary=Counter();totals=[Counter() for _ in range(N)];gaps=[0]*N;maxgap=[0]*N;segments=[];frame_hash=hashlib.sha256();state_hash=hashlib.sha256();frame_index=0
fout=(a.out/'frames.jsonl').open('w');sout=(a.out/'public-states.jsonl').open('w')
vid=None
if a.video:
 vid=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','160x214','-r','60000/1001','-i','-','-vf','scale=640:480:flags=neighbor,setsar=1','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',str(a.out/'gameplay-silent.mp4')],stdin=subprocess.PIPE)
def close_gaps():
 for i,g in enumerate(gaps):
  if g:segments.append(g)
  gaps[i]=0
def score(s,st,case,save=False):
 global frame_index
 frame_index+=1
 tv=TV.fullmatch(s.command('TV FRAME').decode());assert tv
 total=int(tv[3]);summary['frames']+=1;summary['regular262']+=total==262
 pic=a.out/'capture.png';s.command(f'SCREENSHOT {pic}')
 rgb=native_picture(pic,(int(tv[1]),int(tv[2])));raw=bytes(c for px in rgb for c in px)
 if vid:vid.stdin.write(raw)
 rawhash=hashlib.sha256(raw).hexdigest();frame_hash.update(bytes.fromhex(rawhash))
 def v(ad):return st[ad-0x80]
 public={str(ad):v(ad) for ad in [*range(0x80,0x89),0x90,*range(0x91,0xa5),0xa6,0xa9,*range(0xaa,0xb4),0xba,0xc8,0xcf,0xd6,0xdf,*range(0xe0,0xe5),0xf6]}
 line=json.dumps(public,sort_keys=True);sout.write(line+'\n');state_hash.update(line.encode())
 dying=3<=v(0xb3)<=26
 active=v(0xa9)<128 and (dying or (v(0xac)>0 and v(0xb3)==0)) and v(0xba)<4
 row={'frame':frame_index,'case':case,'raster':total,'raw_sha256':rawhash,'active':active}
 if total!=262 or not active:
  close_gaps();fout.write(json.dumps(row)+'\n');return
 white=colored(rgb,WHITE);yellow=colored(rgb,YELLOW);gold=colored(rgb,GOLD);brown=colored(rgb,BROWN)
 player=expected_mask(player_mask43(v(0x82),v(0x83),v(0x9a)) if os.environ.get('LMO_F43')=='1' else ([int(f'{b:08b}'[::-1],2) for b in pm] if v(0x82)&128 else pm),v(0x80),v(0x81)+13)
 shot={(v(0x85),v(0x86)+13)} if v(0x84) else set()
 key=expected_mask(km,v(0xb0),v(0xb1)+13) if v(0xaf)==1 else set()
 death=set().union(*(expected_mask(deaths[int(v(0xa0+i)>=13)],v(0x91+i),v(0x96+i)+13) for i in range(N) if 0<v(0xa0+i)<255))
 actor={i:expected_mask(masks[(v(0x9b+i)>>2)&7],v(0x91+i),v(0x96+i)+13) for i in range(N) if v(0xa0+i)==255}
 red=colored(rgb,(255,141,141))
 pdeath=expected_mask(deaths[int(v(0xb3)>=15)],v(0x80),v(0x81)+13) if dying else set()
 if dying:player=set()
 death|=pdeath
 union=set().union(*actor.values());obs=[];fullcount=0
 for i in range(N):
  if i not in actor:
   if gaps[i]:segments.append(gaps[i]);gaps[i]=0
   continue
  m=actor[i];ex=m-set().union(*(q for j,q in actor.items() if j!=i),death,player,shot,key)
  vis=len(m&white);ev=len(ex&white)
  category='coincident_only' if not ex else 'absent' if vis==0 else 'ambiguous' if ev==0 else 'full' if m<=white else 'partial'
  totals[i]['living']+=1;totals[i][category]+=1;summary[category]+=1;fullcount+=int(m<=white)
  if category=='absent':gaps[i]+=1;maxgap[i]=max(maxgap[i],gaps[i])
  elif gaps[i]:segments.append(gaps[i]);gaps[i]=0
  obs.append({'id':i,'visible':vis,'expected':len(m),'exclusive_visible':ev,'exclusive_expected':len(ex),'category':category})
 errors={'red_extra':len(red-death),'red_player_missing':len(pdeath-red),'white_extra':len(white-union),'player_missing':len(player-yellow),'yellow_extra':len(yellow-player-shot),'shot_missing':len((shot-player)-yellow),'wall_missing':len(walls[v(0xba)]-brown),'gold_extra':len(gold-key)}
 for k,n in errors.items():summary[k]+=n
 summary['active_frames']+=1;summary['simultaneous_'+str(fullcount)]+=1
 if key:
  summary['key_frames']+=1;summary['key_full']+=key<=gold
  summary['key_lit_frames']+=v(0x90)%3!=2
  if v(0x90)%3!=2:summary['key_lit_missing']+=len((key-((white&union)|(red&death)|(yellow&(player|shot))))-gold)
 row.update(actors=obs,errors=errors,clock=v(0x90),room=v(0xba),key_pixels=len(key&gold))
 fout.write(json.dumps(row)+'\n')
 if save or any(errors.values()):(a.out/f'{frame_index:05d}.png').write_bytes(pic.read_bytes())

def corpus():
 rng=random.Random(7362092514)
 for room,rows in enumerate(maps):
  legal=[(x,y) for y in range(8,160) for x in range(4,149) if walkable(rows,(x,y))]
  if a.suite=='death':
   # P0 upper and lower return with a red player and a second red actor;
   # nearby live whites and genuine overlap remain scheduler-controlled.
   for pos in ('upper','lower','overlap'):
    for phase in (26,14):
     player=next(p for p in legal if 65<=p[1]<=110 and any(q[1]<p[1]-25 for q in legal) and any(q[1]>p[1]+25 for q in legal))
     px,py=player
     far=next(q for q in legal if (q[1]<py-25 if pos=='upper' else q[1]>py+25))
     dead=next(q for q in legal if abs(q[0]-px)>12 and abs(q[1]-py)<=3 and (abs(q[0]-far[0])>12 or abs(q[1]-far[1])>12))
     live=far if pos!='overlap' else player
     yield f'{room}-death-{pos}-{phase}',room,player,[dead,live],(0,2),False,{0xac:0,0xb3:phase,0x84:0,0xa0:24 if phase==26 else 12,0xa1:255}
   continue
  if a.suite=='edge':
   # Strict same-Y, all eight exact animation masks over the four maps,
   # player+shot in the same band, and legally placed floor key.
   while True:
    yy=rng.choice(legal)[1];xs=[]
    for xx in range(4,149):
     if (xx,yy) in legal and all(abs(xx-z)>=9 for z in xs):xs.append(xx)
    if len(xs)>=7:break
   for count in range(1,N+1):
    forms=tuple((room*2+i+count)%8 for i in range(count));actors=[(x,yy) for x in xs[1:count+1]]
    extra={0xb0:xs[5],0xb1:yy,0x84:1,0x85:xs[6],0x86:yy+4,0x87:8}
    yield f'{room}-strict-same-y-{count}',room,(xs[0],yy),actors,forms,count<N,extra
   for life in (12,24):
    extra={0xa0:life,0xb0:xs[5],0xb1:yy,0x84:1,0x85:xs[6],0x86:yy+4,0x87:8}
    yield f'{room}-death-{life}',room,(xs[0],yy),[(xs[1],yy),(xs[2],yy)],(2,7),True,extra
   continue
  # Include close vertical reuse boundaries; preserve original logical coordinates.
  for gap in (7,8,9,10,11,12,13,14):
   pairs=[(q,(q[0],q[1]+gap)) for q in legal if (q[0],q[1]+gap) in legal and q[1]<130]
   one,two=rng.choice(pairs);player=rng.choice([q for q in legal if all(abs(q[0]-x)>12 or abs(q[1]-y)>20 for x,y in (one,two))])
   yield f'{room}-small-gap{gap}',room,player,[one,two],(2,3),False
  for count in range(1,N+1):
   for kind in ('same-y','spread'):
    while True:
     chosen=[];pool=legal if kind=='spread' else [q for q in legal if q[1]==rng.choice(legal)[1]]
     for _ in range(count):
      avail=[q for q in pool if all(abs(q[0]-x)>=9 or abs(q[1]-y)>=9 for x,y in chosen)]
      if not avail:break
      chosen.append(rng.choice(avail))
     if len(chosen)==count:break
    player=rng.choice([q for q in legal if all(abs(q[0]-x)>12 or abs(q[1]-y)>20 for x,y in chosen)])
    kpos=rng.choice([q for q in legal if all(abs(q[0]-x)>9 or abs(q[1]-y)>10 for x,y in [player,*chosen])])
    yield f'{room}-{kind}-{count}',room,player,chosen,tuple(rng.randrange(4) for _ in chosen),count<N,{0xb0:kpos[0],0xb1:kpos[1]}

record('identity',rom_sha256=hashlib.sha256(rom).hexdigest(),mode='controller-only replay' if a.replay else 'RAM-injected native fixtures',masks=masks)
with Session([str(a.emulator or BIN),'HEADLESS',str(a.build/'let-me-out.bin')],'HEALTH-d1-raster-lab',session_limit=1800) as s:
 s.receive(monotonic()+30)
 if a.replay:
  # Read all RAM at a bank-validated video Frame entry, before the next raster.
  # STEP FRAME boundary peeks may straddle a still-running overscan update.
  oldroom=None
  s.command(f'BREAK PC 0x{sy["Frame"]:04x}');s.command('RUN')
  for line in a.replay.open():
   if not line.startswith('{'):continue
   row=json.loads(line)
   if row.get('event')!='tx':continue
   cmd=bytes.fromhex(row['hex']).decode().rstrip('\x04')
   if cmd.startswith('STICK LEFT '):s.command(cmd)
   elif cmd=='STEP FRAME':
    st=peek(s,range(0x80,0x100));s.command('RUN')
    if oldroom!=st[0x3a]:close_gaps()
    oldroom=st[0x3a];score(s,st,'frame-locked-controller-replay')
  s.command('CLEAR BREAKS')
 else:
  for _ in range(24):s.command('STEP FRAME')
  s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE')
  s.command(f'BREAK PC 0x{sy["Frame"]:04x}');s.command('RUN')
  for fi,fixture in enumerate(corpus()):
   if a.pose_limit and fi>=a.pose_limit:break
   name,room,player,actors,forms,key=fixture[:6]
   close_gaps()
   for clock in range(a.phases):
    st=[0]*128
    d={0x80:player[0],0x81:player[1],0x82:8,0x88:0,0x90:clock,0xa9:0,0xac:3,0xa6:1,0xba:room,0xaf:int(key),0xb0:actors[-1][0],0xb1:actors[-1][1]+10,0xb2:0,0xb3:0,0x84:0}
    for i in range(N):
     d.update({0xa0+i:255 if i<len(actors) else 0,0x91+i:actors[i][0] if i<len(actors) else 12,0x96+i:actors[i][1] if i<len(actors) else 82,0x9b+i:forms[i]*4 if i<len(actors) else 0})
    if N==4:d.update({0xa4:0,0x95:0,0x9a:0,0x9f:0,0xae:len(actors) if key else 0})
    if len(fixture)>6:d.update(fixture[6])
    if clock:d.pop(0x95,None)
    if os.environ.get('LMO_F43')=='1':
     d[0x83]=int(a.pose.startswith('fire'));d[0x9a]=int(a.pose.startswith('run'));d[0x82]=({'fire_up':1,'fire_down':2,'run1':136}.get(a.pose,8))|(4 if clock&1 else 0)
    for ad,v in d.items():s.command(f'POKE 0x{ad:04x} 0x{v:02x}')
    st=peek(s,range(0x80,0x100));s.command('RUN');score(s,st,name,clock in (0,1,2))
  s.command('CLEAR BREAKS')
close_gaps();fout.close();sout.close()
if vid:vid.stdin.close();assert vid.wait()==0
segments.sort();pct=lambda q:segments[min(len(segments)-1,int((len(segments)-1)*q))] if segments else 0
result={'rom_sha256':hashlib.sha256(rom).hexdigest(),'summary':dict(summary),'actors':[dict(x) for x in totals],'max_absence':maxgap,'absence_histogram':dict(Counter(segments)),'absence_p95':pct(.95),'absence_p99':pct(.99),'raw_frame_stream_sha256':frame_hash.hexdigest(),'public_state_stream_sha256':state_hash.hexdigest(),'scope':'controller-only replay' if a.replay else 'RAM-injected native fixtures'}
(a.out/'summary.json').write_text(json.dumps(result,indent=2));record('lab_summary',**result)
