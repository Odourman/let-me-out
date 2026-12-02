"""Legal same-band, nonoverlapping key/player/shot on every runtime map.
Direct fixture; actual gameplay logic and TIA raster, not a synthetic picture.
"""
import argparse,random,hashlib,json
from pathlib import Path
from time import monotonic
from collections import Counter
from capture import BIN,Session,record
from prove_progression import frame,walkable,read_state,SHAPES
from door_trial import controller
from map_bank import load_maps,MAPS
from build import ROOT,HERE
from replay import peek
from phase import symbols,stop_at
from aperture_audit import native_picture
from audit import KEY,GOLD
from pixels import PLAYER,WHITE,YELLOW,BROWN,colored,expected_mask
from animation_oracle import npc_phases,player_mask
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('out',type=Path);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);out=a.out.resolve();rng=random.Random(3017);record('identity',sha256=hashlib.sha256(a.rom.read_bytes()).hexdigest())
with Session([str(BIN),'HEADLESS',str(a.rom.resolve())],'polish-all-key',session_limit=180) as s:
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME');controller(s,None)
 video=symbols(a.rom.parent/'video.sym')
 for room,rows in enumerate(load_maps(ROOT,HERE).values()):
  wall={(x,y+13) for y in range(8,168) for x in range(160) if rows[y//8][x//4]=='#'}
  for n in range(10):
   while True:
    y=rng.randrange(12,150);pool=[x for x in range(4,145) if walkable(rows,(x,y))];xs=[]
    for i in range(7):
     candidates=[x for x in pool if all(abs(x-u)>=9 for u in xs)]
     if not candidates:break
     xs.append(rng.choice(candidates))
    if len(xs)==7:break
   for phase in (0,1,2):
    stop_at(s,video['Frame']);d={0xa9:0,0xac:3,0xba:room,0x80:xs[0],0x81:y,0x84:1,0x85:xs[6],0x86:y+4,0x87:8,0x88:0,0x90:phase,0xa6:1,0xae:0,0xaf:1,0xb0:xs[1],0xb1:y,0xb2:0,0xb3:0}
    for base,vals in [(0x91,xs[1:6]),(0x96,[y]*5),(0x9b,[0,4,8,12,0]),(0xa0,[0,255,255,255,255])]:d.update({base+i:v for i,v in enumerate(vals)})
    for addr,val in d.items():s.command(f'POKE 0x{addr:04x} 0x{val:02x}')
    s.command('STEP FRAME');state=read_state(s);shot,bx,by,clock=peek(s,[0x84,0x85,0x86,0x90]);dirs=peek(s,range(0x9b,0xa0));counts=Counter();bounds=frame(s,counts);img=out/f'{room}-{n}-{phase}.png';s.command(f'SCREENSHOT {img}');rgb=native_picture(img,bounds)
    def gait(mask,phase):
     return npc_phases()[next(i for i,m in enumerate(SHAPES) if list(m)==list(mask))][int(phase)]
    masks=[expected_mask(gait(SHAPES[(v>>2)&3],bool(v&16)),x,z+13) for v,(x,z,life) in zip(dirs,state[1]) if life==255];white=colored(rgb,WHITE);yellow=colored(rgb,YELLOW);gold=colored(rgb,GOLD);brown={xy for xy in colored(rgb,BROWN) if 21<=xy[1]<181};player=expected_mask(player_mask(peek(s,[0x82])[0]),state[0][0],state[0][1]+13);key=expected_mask(KEY,state[4][0],state[4][1]+13);missile={(bx,by+13)} if shot else set();expected_key=key if clock%3!=2 else set()
    record('key_all',room=MAPS[room],n=n,phase=clock,key_expected=len(expected_key),key_visible=len(key&gold),player_missing=len(player-yellow),shot_expected=len(missile),shot_visible=len(missile&yellow),white_extra=len(white-set().union(*masks)),yellow_extra=len(yellow-player-missile),gold_extra=len(gold-expected_key),pf_missing=len(wall-brown),pf_extra=len(brown-wall),scanlines=dict(counts),npc_pixels=[[len(m&white),len(m)] for m in masks])
