"""Directed physical events after explicit RAM fixture setup. No synthetic audio."""
import argparse,os,json
from pathlib import Path
from time import monotonic
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'rom/fullgame'))
from capture import Session,BIN,record
from replay import peek
from door_trial import controller
from aperture_audit import TV
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('out',type=Path);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True);os.environ['LMO_PCM_PREFIX']=str((a.out/'events').resolve())
counts=Counter();idx=0
with Session([str(BIN),'HEADLESS',str(a.rom.resolve())],'v4-events',session_limit=120) as s:
 s.receive(monotonic()+30)
 def frame(label):
  global idx
  s.command('STEP FRAME');idx+=1;tv=TV.fullmatch(s.command('TV FRAME').decode());counts[int(tv[3])]+=1
  v=peek(s,[0xdf,0xf6,0xa9,0xac,0x88,0xb3,0xaf,0xaa,0xab,*range(0xa0,0xa5)])
  record('event_frame',label=label,frame=idx-1,ticks=v[0]&15,effect_id=v[0]>>4,phase=v[1],mode=v[2],lives=v[3],hunt=v[4],done=v[5],key=v[6],score=v[7]+256*v[8],life=v[9:]);return v
 def poke(d):
  for addr,v in d.items():s.command(f'POKE 0x{addr:04x} 0x{v:02x}')
 for _ in range(24):frame('menu')
 s.command('STICK LEFT FIRE');frame('start');s.command('STICK LEFT NOFIRE');frame('ready')
 # Active hunt, key pickup. The next frame kills an android during pickup.
 controller(s,None);poke({0xa9:0,0xac:3,0xba:0,0x80:12,0x81:82,0x88:1,0x84:0,0xaf:1,0xb0:12,0xb1:82,0xb2:0,0xb3:0,0x90:0,0xa6:1,**{0x91+i:96 for i in range(5)},**{0x96+i:64+11*i for i in range(5)},**{0xa0+i:255 for i in range(5)}})
 frame('fixture-dispatch');v=frame('pickup-follow');assert v[6]==2 and v[0]>>4==2,v
 poke({0x91:40,0x96:82,0xa0:255,0x84:1,0x85:39,0x86:86,0x87:8});v=frame('kill-interrupts-pickup');assert v[0]>>4==1 and v[9]!=255,v
 for _ in range(12):frame('kill-tail')
 # Final survivor: a real projectile hit, then calm phase must advance by 1.
 poke({0x91:40,0x96:82,0xa0:255,0xa1:0,0xa2:0,0xa3:0,0xa4:0,0x84:1,0x85:39,0x86:86,0x87:8});v=frame('last-kill');assert v[0]>>4==1 and not any(x==255 for x in v[9:]),v
 w=frame('calm-after-last-kill');assert (w[1]-v[1])&255==1,(v,w)
 # Award an extra life on pickup at 450. Life cue wins coincident event.
 poke({0xaa:194,0xab:1,0xe0:0x50,0xe1:4,0xe2:0,0xe3:0,0xaf:1,0xb0:12,0xb1:82,0x80:12,0x81:82,0x84:0});v=frame('pickup-extra-life');assert v[3]==4 and v[0]>>4==6 and v[7]+256*v[8]==500,v
 s.command('PANEL HOLD RESET');v=frame('reset-active-sound');s.command('PANEL RELEASE RESET');w=frame('reset-release');assert v[0]==0 and v[1]==0 and w[3]==3,(v,w)
 # Terminal collision with active cue and one life, then full 12-frame gameover motif.
 poke({0xac:1,0x88:1,0x80:12,0x81:82,0x91:12,0x96:82,0xa0:255,0x84:0,0xaf:0,0xb3:0});v=frame('final-death');assert v[3]==0 and v[0]>>4==5,v
 for _ in range(16):w=frame('gameover-tail')
 assert w[0]==0 and w[3]==0,w
 s.command('STICK LEFT FIRE');v=frame('restart');s.command('STICK LEFT NOFIRE');w=frame('restart-release');assert v[3]==3 and v[0]==0,w
 assert counts[40]==1 and counts[262]==idx-1,counts
 record('event_summary',frames=idx,raster=dict(counts),status='directed PASS')
