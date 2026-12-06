#!/usr/bin/env python3
"""Independent frozen-D exact projectile descending target priority and wall-before-actor.
Synthetic initial actor geometry, real ROM collision resolution, stock Gopher0.57.2.
"""
import sys,time,re,json,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'src/tree/rom/fullgame'))
import capture
capture.record=lambda *a,**k:None
from capture import Session
from map_bank import load_maps
from build import ROOT,HERE
from prove_progression import walkable
ROM=(Path(__file__).resolve().parents[1]/'rom/let-me-out.bin');G=R/'evidence/qualify/gopher-stock';maps=list(load_maps(ROOT,HERE).values())
assert hashlib.sha256(ROM.read_bytes()).hexdigest()=='c0e7e27c2ed8aacceac49d2e88a695027afb6ee0483f5e64ea76f31cfdf6a3b9'
def peek(s,adrs):return [int(re.search(rb'= 0x([0-9a-f]+)',s.command('PEEK 0x%04x'%x))[1],16) for x in adrs]
def poke(s,d):
 for x,val in d.items():s.command(f'POKE 0x{x:04x} 0x{val&255:02x}')
def step(s):
 s.command('STEP FRAME');msg=s.command('TV FRAME').decode();assert 'total: 262' in msg,msg

def spot(rows):
 for y in range(32,105):
  for x in range(30,120):
   if walkable(rows,(x,y)) and rows[y//8][(x-1)//4]=='.':return x,y
 raise AssertionError('no target')
def wall(rows):
 for y in range(25,150):
  for x in range(15,150):
   if rows[y//8][x//4]=='.' and rows[y//8][(x+1)//4]=='#':return x,y
 raise AssertionError('no wall adjacency')
result=[]
with Session([str(G),'HEADLESS',str(ROM)],'independent-shot-priority',session_limit=720) as s:
 s.receive(time.monotonic()+35)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');step(s);s.command('STICK LEFT NOFIRE');step(s)
 for room,grid in enumerate(maps):
  for roster in [(0,3),(1,2),(0,1,2,3),(0,2)]:
   x,y=spot(grid)
   for b in ['LEFT','RIGHT','UP','DOWN','FIRE']:s.command('STICK LEFT NO'+b)
   d={0xa9:0,0xba:room,0x80:12,0x81:82,0x84:0,0x88:0,0x83:0,0xaf:0,0xae:0,0xb2:0,0xb3:0,0xac:3,0xa6:1,0x9f:0,0xaa:100,0xab:0}
   for j in range(4):d.update({0x91+j:x,0x96+j:y,0xa0+j:255 if j in roster else 0,0x9b+j:0})
   poke(s,d);step(s)
   # Preparation moved nothing: Quota=1, stale cursor reset and mandatory first point.
   poke(s,{0x84:1,0x85:x-1,0x86:y,0x87:8,0x9f:0})
   step(s)
   life=peek(s,[0xa0,0xa1,0xa2,0xa3]);shot=peek(s,[0x84])[0]
   dead=[j for j in roster if life[j]==24]
   expected=max(roster)
   assert dead==[expected] and shot==0,(room,roster,life,shot)
   result.append({'room':room,'type':'overlap_target_descending','roster':roster,'expected_dead':expected,'life_after':life,'shot':shot,'raster':262})
  # The wall collision is higher priority than synthetic NPC overlap at same pixel.
  x,y=wall(grid)
  for b in ['LEFT','RIGHT','UP','DOWN','FIRE']:s.command('STICK LEFT NO'+b)
  d={0xa9:0,0xba:room,0x80:12,0x81:82,0x84:0,0x88:0,0x83:0,0xaf:0,0xae:3,0xb2:0,0xb3:0,0xac:3,0xa6:1,0x9f:0,0xaa:100,0xab:0}
  for j in range(4):d.update({0x91+j:x+1,0x96+j:y,0xa0+j:255 if j==3 else 0,0x9b+j:0})
  poke(s,d);step(s)
  poke(s,{0x84:1,0x85:x,0x86:y,0x87:8,0x9f:0})
  step(s)
  life=peek(s,[0xa0,0xa1,0xa2,0xa3]);shot=peek(s,[0x84])[0]
  assert life[3]==255 and shot==0,(room,'wall-before-actor',life,shot,x,y)
  result.append({'room':room,'type':'wall_before_actor_synthetic_wall_overlap','solid_at':[x+1,y], 'life_after':life,'shot':shot,'raster':262})
print('PRIORITY_PASS',len(result),'cases; all four rooms',flush=True)
(R/'results/shot-priority.json').write_text(json.dumps({'rom_sha256':hashlib.sha256(ROM.read_bytes()).hexdigest(),'cases':len(result),'results':result},indent=2))
