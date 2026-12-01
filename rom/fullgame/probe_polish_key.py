"""Directed R2 color/GRP ownership with actual floor key, P0 and M0 raster.
POKE seeded, not natural death or key evidence. Each fixture preserves original masks.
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
from phase import symbols,stop_at
from build import HERE as SOURCE_HERE
from aperture_audit import native_picture
from audit import KEY,GOLD
from pixels import PLAYER,WHITE,YELLOW,BROWN,colored,expected_mask
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('out',type=Path);p.add_argument('edge',choices=('top','bottom'));a=p.parse_args();a.out.mkdir(parents=True);out=a.out.resolve()
rows=load_maps(ROOT,HERE)['B_OPEN_02'];wall={(x,y+13) for y in range(8,168) for x in range(160) if rows[y//8][x//4]=='#'}
with Session([str(BIN),'HEADLESS',str(a.rom.resolve())],'independent-color-r2',session_limit=420) as s:
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
 s.command('POKE 0x00ba 0x01');controller(s,None);s.command('STEP FRAME');assert peek(s,[0xba])==[1]
 video=symbols(a.rom.parent/'video.sym')
 for left in range(60,65):
  for form in (0,1):
   for clock0 in (1,9):
    name=f'x{left}-form{form}-phase{clock0}'
    stop_at(s,video['Frame'])
    d={0xa9:0,0xac:3,0xba:1,0x80:12,0x81:86,0x84:1,0x85:32,0x86:90,0x87:8,0x88:0,0x90:clock0,0xa6:1,0xae:0,0xaf:1,0xb0:left+64,0xb1:86,0xb2:0,0xb3:0}
    for base,vals in [(0x91,(left+64,24,90,104,left)),(0x96,(86,)*5),(0x9b,(0,8,12,4,form*4)),(0xa0,(0,255,255,255,255))]:d.update({base+i:v for i,v in enumerate(vals)})
    for addr,v in d.items():s.command(f'POKE 0x{addr:04x} 0x{v:02x}')
    s.command('STEP FRAME');state=read_state(s);shot,bx,by,clock=peek(s,[0x84,0x85,0x86,0x90]);forms=[(n>>2)&3 for n in peek(s,range(0x9b,0xa0))];counts=Counter();bounds=frame(s,counts);img=out/f'{name}.png';s.command(f'SCREENSHOT {img}');rgb=native_picture(img,bounds)
    masks=[expected_mask(SHAPES[f],x,y+13) for f,(x,y,life) in zip(forms,state[1]) if life==255];white=colored(rgb,WHITE);yellow=colored(rgb,YELLOW);brown={xy for xy in colored(rgb,BROWN) if 21<=xy[1]<181};player=expected_mask(PLAYER,state[0][0],state[0][1]+13);key=expected_mask(KEY,state[4][0],state[4][1]+13);missile={(bx,by+13)} if shot else set();expected_key=key if clock%12<8 else set()
    record('horizontal_key',name=name,scanlines=dict(counts),state=state,forms=forms,phase=clock,npc_pixels=[[len(m&white),len(m)] for m in masks],npc_extra=len(white-set().union(*masks)),player_missing=len(player-yellow),shot_visible=len(missile&yellow),shot_active=shot,shot_xy=[bx,by],key_visible=len(key&colored(rgb,GOLD)),key_expected=len(expected_key),yellow_extra=len(yellow-player-missile),gold_extra=len(colored(rgb,GOLD)-expected_key),missing_pf=len(wall-brown),extra_pf=len(brown-wall),planner=peek(s,[0xdc,0xde,0xec,0xef,0xf0,0xf1,0xf4]))
