"""Ten reproducible joystick-only policies; not ten human players.
Logs active-mode, pre/post RAM, movement/animation and raster per input frame.
"""
import argparse,hashlib,random,json
from pathlib import Path
from time import monotonic
from collections import Counter
from capture import BIN,Session,record
from door_trial import controller
from replay import peek
from prove_progression import DIRECTIONS,walkable,aim_for
from build import ROOT,HERE
from map_bank import load_maps,MAPS
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('out',type=Path);p.add_argument('--style',type=int,choices=range(10),required=True);p.add_argument('--seed',type=int,default=403);p.add_argument('--frames',type=int,default=900);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);out=a.out.resolve();rng=random.Random(a.seed);maps=list(load_maps(ROOT,HERE).values());styles=['random burst','continuous fire','patient patrol','edge runner','alternating zigzag','slow taps','long straight','threat retreat','carrier aim','key/door pursuit'];record('identity',sha256=hashlib.sha256(a.rom.read_bytes()).hexdigest(),style=styles[a.style],seed=a.seed,controller_only=True)
with Session([str(BIN),'HEADLESS',str(a.rom.resolve())],'polish-persona',session_limit=720) as s:
 s.receive(monotonic()+30);hist=Counter();prior=None;firing=False;lastdir=None;active=0;bad=[];loss=0;exits=0;restarts=0;movements=[0]*5;gait_errors=0;gait_steps=0;rooms=set();frames=0
 def inp(d,f):
  global lastdir,firing
  if lastdir!=d:controller(s,d);lastdir=d
  if firing!=f:s.command('STICK LEFT FIRE' if f else 'STICK LEFT NOFIRE');firing=f
 for i in range(a.frames+26):
  old=peek(s,range(0x80,0xbb));mode,lives,room,done=old[0x29],old[0x2c],old[0x3a],old[0x33];d=lastdir;f=firing
  if i<24:d=None;f=False
  elif mode>=128 or lives==0:
   d=None;f=not firing
   if f:restarts+=1
  else:
   k=i-24;dirs=['LEFT','RIGHT','UP','DOWN'];px,py=old[:2];actors=[(old[0x11+j],old[0x16+j],old[0x20+j]) for j in range(5)];live=[q for q in actors if q[2]==255];key=old[0x2f]&127
   if a.style==0:
    if k%9==0:d=rng.choice(dirs+[None]);f=rng.random()<.25
    if k%9==2:f=False
   elif a.style==1:
    if k%11==0:d=rng.choice(dirs);f=True
    elif k%11==1:f=False
   elif a.style==2:d=dirs[(k//30)%4];f=k%120==0
   elif a.style==3:d=dirs[(k//90)%4];f=k%37==0
   elif a.style==4:d=dirs[(k//8+int(k//32)%2)%4];f=k%16==0
   elif a.style==5:d=rng.choice(dirs) if k%4==0 else None;f=k%23==0
   elif a.style==6:d='RIGHT' if k%180<90 else 'LEFT';f=k%59==0
   elif a.style==7:
    if k%5==0:
     options=[(min((max(abs(px+dx*4-x),abs(py+dy*4-y)) for x,y,_ in live),default=100),label) for label,(dx,dy) in DIRECTIONS.items() if walkable(maps[room],(px+dx*4,py+dy*4))];d=max(options,default=(0,None))[1]
    f=k%31==0
   elif a.style==8:
    carrier=old[0x2e];target=actors[carrier];aim=aim_for(maps[room],(px,py),target) if target[2]==255 else None
    if aim and not old[4] and not firing:d=aim;f=True
    else:
     f=False
     if k%8==0:d=rng.choice(dirs)
   elif a.style==9:
    gx,gy=(old[0x30],old[0x31]) if key==1 else (74,159 if room&1 else 8) if key==2 else actors[old[0x2e]][:2]
    if key==2 and 64<=px<=88 and py==(159 if room&1 else 8):d='DOWN' if room&1 else 'UP'
    elif k%4==0:
     options=[(abs(px+dx-gx)+abs(py+dy-gy),label) for label,(dx,dy) in DIRECTIONS.items() if walkable(maps[room],(px+dx,py+dy))];d=min(options,default=(0,None))[1]
    f=key==0 and k%29==0
  inp(d,f);s.command('STEP FRAME');frames+=1;total=int(s.command('TV FRAME').decode().split('total: ')[1]);hist[total]+=1
  new=peek(s,range(0x80,0xbb));is_active=mode<128 and lives>0 and done==0;active+=int(is_active);rooms.add(room) if is_active else None
  if i>0 and total!=262:bad.append([i+1,total]);s.command(f'SCREENSHOT {out}/bad-{i+1}.png')
  if is_active and new[0x3a]==room and new[0x33]==0:
   for j in range(5):
    if old[0x20+j]!=255 or new[0x20+j]!=255:continue
    delta=abs(new[0x11+j]-old[0x11+j])+abs(new[0x16+j]-old[0x16+j]);phase=bool((new[0x1b+j]^old[0x1b+j])&16)
    movements[j]+=delta;gait_steps+=bool(delta);gait_errors+=int(bool(delta)!=phase)
  if new[0x2c]<lives:loss+=lives-new[0x2c]
  if new[0x33]==1 and done!=1:exits+=1
  record('frame',index=i+1,active=is_active,room=room,edge='bottom' if room&1 else 'top',scanlines=total,old=old,new=new,direction=d,fire=f)
 record('persona_summary',frames=frames,active=active,scanlines=dict(hist),bad=bad,lives_lost=loss,exits=exits,restarts=restarts,rooms=sorted(rooms),movement=movements,gait_steps=gait_steps,gait_errors=gait_errors)
