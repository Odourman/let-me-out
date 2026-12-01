"""Directed score threshold and HUD probes. Explicit RAM fixtures, not natural play."""
import argparse
from pathlib import Path
from time import monotonic
from collections import Counter
from capture import BIN,Session,record
from prove_progression import frame
from door_trial import controller
from replay import peek
from aperture_audit import native_picture
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('out',type=Path);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);out=a.out.resolve()
def bcd(n):return (n//10%10)*16+n%10
font=['111 101 101 101 111','010 110 010 010 111','111 001 111 100 111','111 001 111 001 111','101 101 111 001 001','111 100 111 001 111','111 100 111 101 111','111 001 010 010 010','111 101 111 101 111','111 101 111 001 111']
font=[d.split() for d in font]
def expected(score,lives):
 text=f'{score:05d}{lives:02d}';return {(offset+4*x+z,y) for digit,offset in zip(text,(0,16,32,48,64,128,144)) for y,r in enumerate(font[int(digit)]) for x,b in enumerate(r) if b=='1' for z in range(4)}
with Session([str(BIN),'HEADLESS',str(a.rom.resolve())],'arcade-score-hud') as s:
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 s.command('POKE 0x00a9 0x00')
 for score,lives,gate,expected_lives,nextgate in [(0,3,0,3,0),(450,3,0,4,1),(470,4,1,4,1),(1450,4,1,5,2),(2450,5,2,6,3),(9945,12,10,12,10),(65500,60,65,61,66)]:
  # Last case uses 65450 ->65500, not an overflowing 16-bit score.
  if score==65500:score=65450
  vals={0xaa:score&255,0xab:score>>8,0xac:lives,0xe0:bcd(score%100),0xe1:bcd(score//100%100),0xe2:score//10000,0xe3:bcd(gate),0x80:12,0x81:82,0xaf:1,0xb0:12,0xb1:82,0x88:0,0x84:0,0xb3:0}
  for addr,val in vals.items():s.command(f'POKE 0x{addr:04x} 0x{val:02x}')
  controller(s,None);counts=Counter();frame(s,counts);bounds=frame(s,counts);lo,hi,actual=peek(s,[0xaa,0xab,0xac]);d=peek(s,range(0xe0,0xe4));assert (lo+hi*256,actual,d[3])==(score+50,expected_lives,bcd(nextgate)),(score,lo,hi,actual,d)
  name=f'{score+50}-{actual}';img=out/f'{name}.png';s.command(f'SCREENSHOT {img}');rgb=native_picture(img,bounds)
  # Locate cyan HUD rows; check exact 3x5 digit PF bitmap.
  from collections import Counter as C
  color=C(rgb[191*160:]).most_common();c=next(c for c,n in color if c not in ((0,0,0),(6,6,6),(199,107,33),(255,255,255),(255,255,0)))
  pixels={(x,y) for y in range(190,214) for x in range(160) if rgb[y*160+x]==c};origin=min(y for x,y in pixels);actual_pixels={(x,y-origin) for x,y in pixels};truth=expected(score+50,actual)
  record('score_hud',score=score+50,lives=actual,gate=d[3],bcd=d[:3],scanlines=dict(counts),hud_origin=origin,color=c,missing=len(truth-actual_pixels),extra=len(actual_pixels-truth),tia=s.command('TIA').decode().strip())
