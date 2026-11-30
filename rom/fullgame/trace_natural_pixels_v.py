"""No-POKE natural joystick replay. Score actual previous-frame logical state.
Sample every fourth frame, plus all floor-key frames; no claims about unsampled frames.
"""
import argparse,json,hashlib
from pathlib import Path
from time import monotonic
from capture import BIN,Session,record
from aperture_audit import native_picture,TV
from audit import KEY
from pixels import PLAYER,WHITE,YELLOW,BROWN,colored,expected_mask
from prove_progression import SHAPES
from replay import peek
from map_bank import MAPS,load_maps
from build import ROOT,HERE
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('inputs',type=Path);p.add_argument('out',type=Path);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);out=a.out.resolve()
maps=list(load_maps(ROOT,HERE).values());walls=[{(x,y+15) for y in range(8,168) for x in range(160) if rows[y//8][x//4]=='#'} for rows in maps]
record('identity',rom_sha256=hashlib.sha256(a.rom.read_bytes()).hexdigest(),input_sha256=hashlib.sha256(a.inputs.read_bytes()).hexdigest())
with Session([str(BIN),'HEADLESS',str(a.rom.resolve())],'natural-pixel-replay',session_limit=720) as s:
 s.receive(monotonic()+30);prior=None;index=0
 for line in a.inputs.open():
  row=json.loads(line)
  if row.get('event')!='tx':continue
  cmd=bytes.fromhex(row['hex']).decode().rstrip('\x04')
  if cmd.startswith('STICK LEFT '):s.command(cmd)
  if cmd!='STEP FRAME':continue
  s.command(cmd);index+=1;state=prior
  prior=peek(s,range(0x80,0xbb))
  if state is None or index<24:continue
  def v(addr):return state[addr-0x80]
  room=v(0xba);key=v(0xaf)&127
  if room>=4 or (index%4 and key!=1):continue
  b=TV.fullmatch(s.command('TV FRAME').decode());assert b
  img=out/f'{index:04d}.png';s.command(f'SCREENSHOT {img}');rgb=native_picture(img,(int(b[1]),int(b[2])))
  white=colored(rgb,WHITE);yellow=colored(rgb,YELLOW);brown={xy for xy in colored(rgb,BROWN) if 23<=xy[1]<183};player=expected_mask(PLAYER,v(0x80),v(0x81)+15);shot={(v(0x85),v(0x86)+15)} if v(0x84) else set();keymask=expected_mask(KEY,v(0xb0),v(0xb1)+15) if key==1 and v(0x90)%12<8 else set()
  masks=[(i,expected_mask(SHAPES[(v(0x9b+i)>>2)&3],v(0x91+i),v(0x96+i)+15)) for i in range(5) if v(0xa0+i)==255];death=set().union(*(expected_mask((0,0x42,0x24,0x18,0xa5,0x18,0x24,0x42,0),v(0x91+i),v(0x96+i)+15) for i in range(5) if 0<v(0xa0+i)<255));union=set().union(*(m for _,m in masks),death)
  # White union cannot establish individual ownership in true pixel overlap.
  # Report unique nonoverlapping mask pixels separately rather than guess.
  parts=[]
  for i,m in masks:
   exclusive=m-set().union(*(q for j,q in masks if j!=i),death,player,shot,keymask)
   parts.append({'id':i,'full':[len(m&white),len(m)],'exclusive':[len(exclusive&white),len(exclusive)],'overlap':len(m-exclusive)})
  record('natural_pixel',frame=index,room=MAPS[room],actors=parts,npc_extra=len(white-union),player_missing=len(player-yellow),yellow_extra=len(yellow-player-shot-keymask),shot_visible=len(shot&yellow),shot_expected=len(shot),key_visible=len(keymask&(yellow-player-shot)),key_expected=len(keymask),pf_missing=len(walls[room]-brown),pf_extra=len(brown-walls[room]),scanlines=int(b[3]))
 lo,hi,lives,room,done=peek(s,[0xaa,0xab,0xac,0xba,0xb3]);record('final_state',frames=index,score=lo+hi*256,lives=lives,room=room,done=done)
