"""Directed life, gameover and saturating score assertions. POKE only in fixtures."""
import argparse
from pathlib import Path
from time import monotonic
from collections import Counter
from capture import BIN,Session,record
from prove_progression import frame
from replay import peek
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('out',type=Path);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);out=a.out.resolve()
with Session([str(BIN),'HEADLESS',str(a.rom.resolve())],'lifecycle',session_limit=60) as s:
 s.receive(monotonic()+30);counts=Counter()
 for _ in range(24):frame(s,counts)
 assert peek(s,[0xa9])==[128];s.command('STICK LEFT FIRE');frame(s,counts);s.command('STICK LEFT NOFIRE');frame(s,counts)
 assert peek(s,[0xa9,0xac])==[0,3]
 room=peek(s,[0xba])[0]
 def poke(d):
  for addr,v in d.items():s.command(f'POKE 0x{addr:04x} 0x{v:02x}')
 # Simultaneous key pickup at 65520 must saturate binary and decimal.
 poke({0xaa:240,0xab:255,0xe0:0x20,0xe1:0x55,0xe2:6,0xe3:0x66,0x80:12,0x81:82,0xaf:1,0xb0:12,0xb1:82,0x88:0,0x84:0,0xb3:0})
 frame(s,counts);frame(s,counts);assert peek(s,[0xaa,0xab,0xe0,0xe1,0xe2])==[255,255,0x35,0x55,6]
 record('saturation',score=65535,bcd=peek(s,[0xe0,0xe1,0xe2]))
 # Real collision after a directed fixture, one remaining life.
 poke({0xac:1,0x88:1,0x80:12,0x81:82,0x91:12,0x96:82,0xa0:255,0xa6:1,0x84:0,0xaf:0})
 frame(s,counts);assert peek(s,[0xac])==[0]
 frame(s,counts);s.command(f'SCREENSHOT {out}/gameover.png')
 assert peek(s,[0xaa,0xab])==[255,255]
 s.command('STICK LEFT FIRE');frame(s,counts);s.command('STICK LEFT NOFIRE');frame(s,counts)
 assert peek(s,[0xaa,0xab,0xac,0xa9])==[0,0,3,0]
 record('lifecycle',restart=True,score=0,lives=3,scanlines=dict(counts))
