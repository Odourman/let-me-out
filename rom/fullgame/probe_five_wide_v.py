"""Directed independent-GRP1 horizontal pair tests on actual Gopher images.
Fixtures use RAM POKE, never count as natural joystick evidence.
"""
import argparse
from pathlib import Path
from time import monotonic
from collections import Counter
from capture import BIN,Session,record
from prove_progression import carry_fixture,frame,read_state,SHAPES
from door_trial import controller
from map_bank import load_maps
from build import ROOT,HERE
from replay import peek
from aperture_audit import native_picture
from pixels import PLAYER,WHITE,YELLOW,BROWN,colored,expected_mask
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('out',type=Path);p.add_argument('edge',choices=('top','bottom'));p.add_argument('--sweep',action='store_true');a=p.parse_args();a.out.mkdir(parents=True);out=a.out.resolve()
rows=load_maps(ROOT,HERE)['B_OPEN_02'];wall={(x,y+15) for y in range(8,168) for x in range(160) if rows[y//8][x//4]=='#'}
cases=[]
for gap in (32,64):
 for x in (43,45,49):
  for left in ((22,24,28,32) if gap==32 else (16,20,24,28,32)):
   for shape in range(4):
    cases.append((f'five-g{gap}-x{x}-left{left}-shape{shape}',(x+64,left+gap,left,x+32,x),(1,shape,0,3,0),34,(86,)*5))
    cases.append((f'five-g{gap}-x{x}-left{left}-shape{shape}-adj',(x+64,left+gap-1,left,x+32,x),(1,shape,0,3,0),34,(86,)*5))
with Session([str(BIN),'HEADLESS',str(a.rom.resolve())],'independent-grp1-r1',session_limit=600) as s:
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 carry_fixture(s,a.edge,Counter());controller(s,None);s.command('STEP FRAME');assert peek(s,[0xba])==[1]
 for name,xs,forms,py,ys in cases:
  for base,vals in [(0x91,xs),(0x96,ys),(0x9b,tuple(f*4 for f in forms)),(0xa0,(255,)*5)]:
   for addr,val in enumerate(vals,base):s.command(f'POKE 0x{addr:04x} 0x{val:02x}')
  for addr,val in ((0x80,12),(0x81,py),(0x84,0),(0x88,0),(0xaf,0),(0x90,1),(0xa6,1),(0xb2,0),(0xb3,0)):
   s.command(f'POKE 0x{addr:04x} 0x{val:02x}')
  s.command('STEP FRAME');state=read_state(s);forms=[(n>>2)&3 for n in peek(s,range(0x9b,0xa0))];counts=Counter();bounds=frame(s,counts);img=out/f'{name}.png';s.command(f'SCREENSHOT {img}');rgb=native_picture(img,bounds)
  masks=[expected_mask(SHAPES[f],x,y+15) for f,(x,y,life) in zip(forms,state[1]) if life==255];white=colored(rgb,WHITE);yellow=colored(rgb,YELLOW);brown={xy for xy in colored(rgb,BROWN) if 23<=xy[1]<183};player=expected_mask(PLAYER,state[0][0],state[0][1]+15)
  record('horizontal_pair',name=name,scanlines=dict(counts),state=state,forms=forms,npc_pixels=[[len(m&white),len(m)] for m in masks],npc_extra=len(white-set().union(*masks)),player_missing=len(player-yellow),player_extra=len(yellow-player),missing_pf=len(wall-brown),extra_pf=len(brown-wall),missing_pf_xy=sorted((x,y-15) for x,y in wall-brown),planner=peek(s,[0xdc,0xde,0xec,0xef,0xf0,0xf1,0xf4]))
