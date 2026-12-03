"""Directed open-lane speed measurement, real fire input, all five actors and stages."""
import argparse,hashlib
from pathlib import Path
from time import monotonic
from collections import Counter
from capture import Session,BIN,record
from phase import symbols,stop_at
from replay import peek
from door_trial import controller
from map_bank import load_maps
from build import ROOT,HERE
from prove_progression import walkable
from aperture_audit import TV
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);a=p.parse_args();rows=list(load_maps(ROOT,HERE).values())[0];ys=[64,75,86,97];assert all(walkable(rows,(96,y)) for y in ys);record('identity',sha256=hashlib.sha256(a.rom.read_bytes()).hexdigest())
with Session([str(BIN),'HEADLESS',str(a.rom.resolve())],'speed-directed',session_limit=180) as s:
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
 def sample():return [peek(s,range(b,b+4)) for b in (0x91,0x96,0x9b,0xa0)]
 for level in [0,4,8]:
  controller(s,None);s.command('STICK LEFT NOFIRE');d={0xa9:level,0xac:3,0xba:0,0x80:12,0x81:82,0x83:0,0x84:0,0x88:0,0xaf:0,0xb2:0,0xb3:0,0x90:0,0xa6:0}
  for base,vals in [(0x91,[96]*4),(0x96,ys),(0x9b,[2,6,10,14]),(0xa0,[255]*4)]:d.update({base+i:v for i,v in enumerate(vals)})
  d.update({0xa4:0,0xae:3})
  for addr,val in d.items():s.command(f'POKE 0x{addr:04x} 0x{val:02x}')
  # One frame allows dispatch to the intended A map; start measurement afterwards.
  s.command('STEP FRAME')
  for phase in ('patrol','hunt'):
   old=sample();dist=[0]*4;steps=[0]*4;maxstep=[0]*4;gait_errors=0;bad=[];hunt_seen=[];hits=[]
   if phase=='hunt':controller(s,'UP');s.command('STICK LEFT FIRE')
   for f in range(30):
    s.command('STEP FRAME');tv=TV.fullmatch(s.command('TV FRAME').decode());new=sample();hunt,shot,done=peek(s,[0x88,0x84,0xb3]);hunt_seen.append(hunt)
    if int(tv[3])!=262:bad.append([f,int(tv[3])])
    if phase=='hunt' and f==0:s.command('STICK LEFT NOFIRE');controller(s,None);hits.append([hunt,shot])
    for i in range(4):
     dx,dy=new[0][i]-old[0][i],new[1][i]-old[1][i];dd=abs(dx)+abs(dy);dist[i]+=dd;steps[i]+=bool(dd);maxstep[i]=max(maxstep[i],dd);gait_errors+=int(bool(dd)!=bool((new[2][i]^old[2][i])&16));assert new[3][i]==255 and not done,(level,phase,new,done)
     assert not (dx and dy) and all(walkable(rows,(old[0][i]+(1 if dx>0 else -1 if dx<0 else 0)*k,old[1][i]+(1 if dy>0 else -1 if dy<0 else 0)*k)) for k in range(1,dd+1))
    old=new
   record('speed_fixture',level=level,phase=phase,frames=30,distance=dist,updates=steps,maxstep=maxstep,px_sec=[round(d*49.94/30,2) for d in dist],gait_errors=gait_errors,bad=bad,hunt_seen=sorted(set(hunt_seen)),first_fire=hits)
