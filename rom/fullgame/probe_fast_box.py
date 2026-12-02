"""Exhaustive packed-mask geometry + actual 6507 directed collision fixtures.
No natural gameplay claims. Test each sub-tile horizontal phase including byte
crossings and both y-edge conditions, preserving the original 8x9 collision.
"""
import argparse,random,hashlib,re
from pathlib import Path
from time import monotonic
from capture import Session,BIN,record
from phase import symbols,stop_at
from map_bank import load_maps,MAPS
from build import ROOT,HERE
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);a=p.parse_args();rom=a.rom.resolve();sy=symbols(rom.parent/'map-service.sym');maps=list(load_maps(ROOT,HERE).values());rng=random.Random(6527)
record('identity',sha256=hashlib.sha256(rom.read_bytes()).hexdigest())
def legacy(rows,x,y):
 return x>152 or y>167 or any(rows[py//8][px//4]=='#' for py in (y,y+8) for px in (x,x+4,x+7))
def merged(packed,x,y):
 if x>152 or y>167:return True
 c=x//32;v=x%32;off=y//8*5+c;left=sum(1<<j for j in range(v//4,min(7,(v+7)//4)+1));right=0 if v<25 else 1 if v<29 else 3
 return bool((packed[off]|packed[off+5])&left or right and (packed[off+1]|packed[off+6])&right)
for i,rows in enumerate(maps):
 packed=[sum((c=='#')<<j for j,c in enumerate(row[k:k+8])) for row in rows for k in range(0,40,8)]
 for y in range(256):
  for x in range(256):assert legacy(rows,x,y)==merged(packed,x,y),(i,x,y)
record('geometry_equivalence',byte_input_pairs=4*256*256)
with Session([str(BIN),'HEADLESS',str(rom)],'fast-box-cpu',session_limit=180) as s:
 s.receive(monotonic()+30)
 # Directly enter the actual subroutine with a synthetic RTS return address.
 # No game changes outside this directed CPU fixture.
 n=0;worst=0
 for i,rows in enumerate(maps):
  cases=[(x,y) for x in range(24,56) for y in (8,39,80,127,159)]+[(x,y) for x,y in [(0,0),(152,159),(153,80),(255,255),(24,167),(24,168),(24,255)]]+[(rng.randrange(153),rng.randrange(168)) for _ in range(48)]
  for x,y in cases:
   s.command('CARTRIDGE SETBANK 2')
   for addr,val in [(0x8c,x),(0x8d,y),(0xd9,0),(0xda,0xf9+i),(0xfe,0x7f),(0xff,0xff)]:s.command(f'POKE 0x{addr:04x} 0x{val:02x}')
   s.command('CPU SET SP 253');s.command(f"CPU SET PC 0x{sy['HealthHitBox']}");before=s.command('TV').decode();after=stop_at(s,'ff80');cpu=s.command('CPU').decode().strip();carry=cpu.endswith('C');expected=legacy(rows,x,y)
   assert carry==expected,(i,x,y,cpu,expected)
   n+=1;record('box_cpu',room=MAPS[i],x=x,y=y,carry=carry,expected=expected,before=before,after=after,cpu=cpu)
 record('box_summary',actual_cpu_cases=n)
