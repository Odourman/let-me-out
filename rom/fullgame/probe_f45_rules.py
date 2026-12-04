"""Directed actual CPU/TIA fixtures, not a natural playthrough. No fake PASS."""
import argparse,hashlib
from pathlib import Path
from time import monotonic
from collections import Counter
from capture import BIN,Session,record
from door_trial import controller
from prove_progression import frame,walkable,SHAPES
from map_bank import MAPS,load_maps
from build import ROOT,HERE,DOOR_ROWS
from replay import peek
from aperture_audit import native_picture,BLACK
from pixels import BROWN,colored
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('out',type=Path);p.add_argument('--baseline',action='store_true');a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);out=a.out.resolve();maps=list(load_maps(ROOT,HERE).values());counts=Counter();record('identity',sha256=hashlib.sha256(a.rom.read_bytes()).hexdigest())
with Session([str(BIN),'HEADLESS',str(a.rom.resolve())],'polish-rules',session_limit=180) as s:
 s.receive(monotonic()+30)
 for _ in range(24):frame(s,counts)
 assert peek(s,[0xa9])==[128];s.command('STICK LEFT FIRE');frame(s,counts);s.command('STICK LEFT NOFIRE');frame(s,counts)
 def poke(d):
  for addr,v in d.items():s.command(f'POKE 0x{addr:04x} 0x{v:02x}')
 def shot_picture(n):
  b=frame(s,counts);im=out/f'{n}.png';s.command(f'SCREENSHOT {im}');return native_picture(im,b)
 for i,rows in enumerate(maps):
  edge=i&1;y=159 if edge else 8;d='DOWN' if edge else 'UP';other='UP' if edge else 'DOWN';oy=8 if edge else 159
  controller(s,None);poke({0xa9:0,0xac:3,0xba:i,0xb3:0,0xaf:0,0xb2:0,0x88:0,0x84:0,0x80:74,0x81:y,0xa0:0,0xa1:0,0xa2:0,0xa3:0,0xa4:0})
  frame(s,counts);rgb=shot_picture(f'{i}-locked');brown=colored(rgb,BROWN)
  expected=set()
  for yy in list(range(8))+list(range(168,176)):
   for x in range(160):
    isdoor=(yy>=168)==bool(edge);tile=min(x,159-x)//4
    if not isdoor or tile<12 or DOOR_ROWS[yy%8]&(1<<(tile-12)):expected.add((x,yy+13))
  seen={(x,yy) for x,yy in brown if 13<=yy<21 or 181<=yy<189};record('door_pixel_comparison',room=MAPS[i],missing=sorted(expected-seen),extra=sorted(seen-expected))
  controller(s,d);frame(s,counts);assert peek(s,[0x81,0xb2,0xb3])==[y,0,0]
  controller(s,None);poke({0x81:oy,0xaf:2});controller(s,other);frame(s,counts);assert peek(s,[0x81,0xb2,0xb3])==[oy,0,0]
  controller(s,None);poke({0x81:y});controller(s,d);frame(s,counts);assert peek(s,[0xb2,0xb3])==[1,0]
  controller(s,None);frame(s,counts);rgb=shot_picture(f'{i}-open');start=181 if edge else 13
  aperture={(x,yy) for yy in range(start,start+8) for x in range(64,96)};record('aperture_pixel_comparison',room=MAPS[i],black=sum(rgb[yy*160+x]==BLACK for x,yy in aperture))
  controller(s,d)
  for _ in range(12):
   frame(s,counts)
   if peek(s,[0xb3])==[1]:break
  assert peek(s,[0xb3])==[1]
  record('door',room=MAPS[i],edge='bottom' if edge else 'top',locked_pixels=len(seen),aperture=256,wrong_edge_blocked=True,physical_exit=True)
  controller(s,None);frame(s,counts)
 # Actual key pickup raises the session record; a shot kill lowers current
 # score without changing the prior record. Directed score fixture only.
 poke({0xa9:0,0xac:3,0xba:0,0xb3:0,0xaa:100,0xab:0,0xe0:0,0xe1:1,0xe2:0,0xe3:0,0xc8:0,0xcf:0,0xd6:0,0x80:12,0x81:82,0xaf:1,0xb0:12,0xb1:82,0x88:0,0x84:0,0xa0:0,0xa1:0,0xa2:0,0xa3:0,0xa4:0});frame(s,counts)
 assert peek(s,[0xaa,0xab,0xc8,0xcf,0xd6])==[150,0,0x50,1,0]
 poke({0x91:40,0x96:82,0xa0:255,0x84:1,0x85:39,0x86:86,0x87:8,0xaf:2});frame(s,counts)
 assert peek(s,[0xaa,0xab,0xc8,0xcf,0xd6])==[120,0,0x50,1,0]
 # Keep score/peak and force a real final collision with one life remaining.
 poke({0xac:1,0x88:1,0x80:12,0x81:82,0x91:12,0x96:82,0xa0:255,0x84:0,0xaf:0});frame(s,counts);assert peek(s,[0xac])==[0]
 for _ in range(24 if not a.baseline else 1):frame(s,counts)
 shot_picture('gameover-score120-best150');assert peek(s,[0xaa,0xab,0xc8,0xcf,0xd6])==[120,0,0x50,1,0]
 s.command('STICK LEFT FIRE');frame(s,counts);s.command('STICK LEFT NOFIRE');frame(s,counts);assert peek(s,[0xaa,0xab,0xac,0xc8,0xcf,0xd6])==[0,0,3,0x50,1,0]
 s.command('PANEL HOLD RESET');frame(s,counts);s.command('PANEL RELEASE RESET');frame(s,counts);assert peek(s,[0xaa,0xab,0xac,0xc8,0xcf,0xd6])==[0,0,3,0x50,1,0]
 record('best',score_peak=150,after_penalty=120,restart_preserves=True,console_reset_preserves=True,scanlines=dict(counts))
 # Legal actor contact concurrent with attempted unlock in all maps.
 for i,rows in enumerate(maps):
  edge=i&1;y=159 if edge else 8;d='DOWN' if edge else 'UP'
  controller(s,None)
  poke({0xa9:0,0xac:3,0xba:i,0xb3:0,0xaf:2,0xb2:0,0x88:0,0x84:0,0x80:74,0x81:y,0xa0:0,0xa1:0,0xa2:0,0xa3:0,0xa4:0,0xaa:100,0xab:0})
  frame(s,counts)
  assert walkable(rows,(74,y)),(i,y)
  poke({0x88:1,0xa0:255,0x91:74,0x96:y,0xa6:1})
  controller(s,d);frame(s,counts)
  assert peek(s,[0xac,0xb3,0xb2,0xaf,0xaa,0xab])==[2,2 if a.baseline else 26,0,2,100,0],(i,peek(s,[0xac,0xb3,0xb2,0xaf,0xaa,0xab]))
  record('death_beats_unlock',room=MAPS[i],life=2,door_locked=True,score=100)
 # A top doorway crossing with a legal y=8 actor exactly in the contact box.
 for i in (0,2):
  controller(s,None)
  poke({0xa9:0,0xac:1,0xba:i,0xb3:0,0xaf:2,0xb2:1,0x88:0,0x84:0,0x80:74,0x81:1,0xa0:0,0xa1:0,0xa2:0,0xa3:0,0xa4:0,0xaa:100,0xab:0})
  frame(s,counts)
  assert walkable(maps[i],(74,8))
  poke({0x88:1,0xa0:255,0x91:74,0x96:8,0xa6:1})
  controller(s,'UP');frame(s,counts)
  assert peek(s,[0x81,0xac,0xb3,0xaa,0xab])==[0,0,2 if a.baseline else 26,100,0],(i,peek(s,[0x81,0xac,0xb3,0xaa,0xab]))
  record('death_beats_exit',room=MAPS[i],life=0,no_exit_reward=True)
 record('rules_summary',scanlines=dict(counts),status='PASS')
