"""Real joystick-only title, continuous random rooms and score progression."""
import argparse,hashlib
from collections import Counter
from pathlib import Path
from time import monotonic
from capture import BIN,Session,record
from prove_progression import play_room,frame,audit,read_state
import prove_progression as pp
from aperture_audit import BLACK,native_picture
# Normalize only this new kernel, whose visible room starts at line 43.
pp.native_picture=lambda path,bounds: [BLACK]*160+native_picture(path,bounds)[:-160]
from door_trial import controller
from map_bank import load_maps,MAPS
from build import ROOT,HERE
from replay import peek
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('out',type=Path);p.add_argument('edge',choices=('top','bottom'));p.add_argument('--exits',type=int,default=8);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);out=a.out.resolve()
record('identity',sha256=hashlib.sha256(a.rom.read_bytes()).hexdigest())
with Session([str(BIN),'HEADLESS',str(a.rom.resolve())],'final-natural',session_limit=720) as s:
 s.receive(monotonic()+30);counts=Counter()
 for _ in range(24):frame(s,counts)
 assert peek(s,[0xa9])==[128];s.command(f'SCREENSHOT {out}/title.png')
 s.command('STICK LEFT FIRE');frame(s,counts);s.command('STICK LEFT NOFIRE');frame(s,counts)
 assert peek(s,[0xa9])==[0]
 maps=list(load_maps(ROOT,HERE).values());exits=0;deaths=0
 for i in range(a.exits*3):
  room,lives=peek(s,[0xba,0xac]);assert lives>0
  counts=Counter();controller(s,None);audit(s,out,room,maps[room],counts,f'room-{i+1}',a.edge)
  record('entry',room=MAPS[room],forms=[(n>>2)&3 for n in peek(s,range(0x9b,0xa0))],carrier=peek(s,[0xae])[0],difficulty=peek(s,[0xa9])[0])
  ok=play_room(s,maps[room],a.edge,counts);controller(s,None)
  lo,hi,lives,done=peek(s,[0xaa,0xab,0xac,0xb3]);bcd=peek(s,range(0xe0,0xe4));score=lo+hi*256;decimal=int(''.join(f'{v:02x}' for v in bcd[:3][::-1]));assert decimal==score,(bcd,score)
  record('room_exit',room=MAPS[room],success=ok,reason=done,score=score,lives=lives,bcd=bcd,scanlines=dict(counts),state=read_state(s));assert ok and done in (1,2)
  exits+=done==1;deaths+=done==2
  if lives==0:break
  frame(s,counts);new=peek(s,[0xba])[0];assert new!=room,(new,room)
  if exits>=a.exits:break
 record('finish',exits=exits,deaths=deaths,score=score,lives=lives)
