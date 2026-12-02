"""Seeded legal map coordinates, actual emulator raster capture; not exhaustive population.
Three strata: uniform, same-Y nonoverlap, clustered-Y nonoverlap. No simulation edits
outside directed fixture setup. White union & per-actor masks are both measured.
"""
import argparse,random,json
from pathlib import Path
from time import monotonic
from collections import Counter
from capture import BIN,Session,record
from prove_progression import carry_fixture,frame,read_state,SHAPES,walkable
from door_trial import controller
from map_bank import load_maps,MAPS
from build import ROOT,HERE
from replay import peek
from aperture_audit import native_picture
from pixels import PLAYER,WHITE,YELLOW,BROWN,colored,expected_mask
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('out',type=Path);p.add_argument('edge',choices=('top','bottom'));p.add_argument('--per-stratum',type=int,default=32);p.add_argument('--seed',type=int,default=62913);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);out=a.out.resolve()
rng=random.Random(a.seed)
from animation_oracle import npc_phases,player_mask
GAIT=npc_phases()
def gait(mask,phase):
 return GAIT[next(i for i,m in enumerate(SHAPES) if list(m)==list(mask))][int(phase)]
def separated(pos, others):return all(abs(pos[0]-x)>=8 or abs(pos[1]-y)>=9 for x,y in others)
def cases(rows):
 legal=[(x,y) for y in range(8,160) for x in range(153) if walkable(rows,(x,y))]
 by_y={y:[(x,z) for x,z in legal if z==y] for y in range(8,160)}
 for stratum in ('uniform','same-y','cluster-y'):
  for n in range(a.per_stratum):
   while True:
    y=rng.randrange(8,160);pool=legal if stratum=='uniform' else by_y[y] if stratum=='same-y' else [q for z in range(max(8,y-7),min(160,y+8)) for q in by_y[z]]
    if len(pool)<5:continue
    actors=[]
    for _ in range(5):
     candidates=[q for q in pool if separated(q,actors)]
     if not candidates:break
     actors.append(rng.choice(candidates))
    if len(actors)==5:break
   player=rng.choice([q for q in legal if separated(q,actors)])
   yield stratum,n,player,actors,[rng.randrange(4) for _ in actors]
with Session([str(BIN),'HEADLESS',str(a.rom.resolve())],'legal-coordinate-coverage',session_limit=720) as s:
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 for room,rows in enumerate(load_maps(ROOT,HERE).values()):
  # Directed fixture only: select map and disable title, normal bank dispatch.
  s.command('POKE 0x00a9 0x00');s.command(f'POKE 0x00ba 0x{room:02x}');s.command('STEP FRAME')
  assert peek(s,[0xba])==[room]
  wall={(x,y+13) for y in range(8,168) for x in range(160) if rows[y//8][x//4]=='#'}
  for kind,n,player,actors,forms in cases(rows):
   data={0x80:player[0],0x81:player[1],0x84:0,0x88:0,0xaf:0,0x90:1,0xa6:1,0xb2:0,0xb3:0,0xac:3}
   for base,vals in [(0x91,[q[0] for q in actors]),(0x96,[q[1] for q in actors]),(0x9b,[f*4 for f in forms]),(0xa0,[255]*5)]:data.update({base+i:v for i,v in enumerate(vals)})
   for addr,val in data.items():s.command(f'POKE 0x{addr:04x} 0x{val:02x}')
   s.command('STEP FRAME');state=read_state(s);actualdirs=peek(s,range(0x9b,0xa0));actualforms=[(n>>2)&3 for n in actualdirs];counts=Counter();bounds=frame(s,counts);img=out/f'{room}-{kind}-{n}.png';s.command(f'SCREENSHOT {img}');rgb=native_picture(img,bounds)
   masks=[expected_mask(gait(SHAPES[(v>>2)&3],bool(v&16)),x,y+13) for v,(x,y,life) in zip(actualdirs,state[1]) if life==255];white=colored(rgb,WHITE);yellow=colored(rgb,YELLOW);brown={xy for xy in colored(rgb,BROWN) if 21<=xy[1]<181};pm=expected_mask(player_mask(peek(s,[0x82])[0]),*[state[0][0],state[0][1]+13]);union=set().union(*masks)
   record('coverage',room=MAPS[room],stratum=kind,n=n,seed=a.seed,state=state,forms=actualforms,npc_pixels=[[len(m&white),len(m)] for m in masks],npc_extra=len(white-union),player_missing=len(pm-yellow),player_extra=len(yellow-pm),pf_missing=len(wall-brown),pf_extra=len(brown-wall),scanlines=dict(counts),planned=peek(s,[0xec,0xf4,0xf3,0xf2]))

