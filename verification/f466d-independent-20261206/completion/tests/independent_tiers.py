#!/usr/bin/env python3
"""Independent tier 0/4/8/12 attack-rate and no-wall-cross directed tests.
One actor alive, controllably separated from player; no human difficulty claim.
"""
import sys,re,json,time,collections,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'src/tree/rom/fullgame'))
import capture
capture.record=lambda *a,**k:None
from capture import Session
from map_bank import load_maps
from build import ROOT,HERE
from prove_progression import walkable
ROM=(Path(__file__).resolve().parents[1]/'rom/let-me-out.bin');G=R/'evidence/qualify/gopher-stock'
rows=list(load_maps(ROOT,HERE).values())
def peek(s,adrs):return [int(re.search(rb'= 0x([0-9a-f]+)',s.command('PEEK 0x%04x'%x))[1],16) for x in adrs]
def poke(s,d):
 for x,val in d.items():s.command(f'POKE 0x{x:04x} 0x{val&255:02x}')
def step(s):
 s.command('STEP FRAME');assert 'total: 262' in s.command('TV FRAME').decode()
def choose(grid):
 for y in range(25,145):
  for x in range(20,130):
   if all(walkable(grid,(xx,y)) for xx in range(x,x+49)):
    return (x,y,x+48,y)
 for x in range(20,130):
  for y in range(20,100):
   if all(walkable(grid,(x,yy)) for yy in range(y,y+49)):
    return (x,y,x,y+48)
 return None
result=[]
with Session([str(G),'HEADLESS',str(ROM)],'independent-difficulty-tier',session_limit=720) as s:
 s.receive(time.monotonic()+15)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');step(s);s.command('STICK LEFT NOFIRE');step(s)
 for room,grid in enumerate(rows):
  pair=choose(grid)
  if pair is None:print('NO_LONG_CLEAR_CORRIDOR',room,flush=True);continue
  ax,ay,px,py=pair
  for tier in [0,4,8,12]:
   poke(s,{0xa9:tier,0xba:room,0x80:px,0x81:py,0x84:0,0x88:1,0x83:0,0xaf:0,0xb2:0,0xb3:0,0xac:3,0xa0:255,0xa1:0,0xa2:0,0xa3:0,0xa4:0,0xa5:0,0xa6:0,0x91:ax,0x96:ay,0x9b:0})
   step(s)
   start=peek(s,[0x91,0x96]);trail=[];delta=0;old=start;replay=[]
   for frame in range(35):
    step(s);new=peek(s,[0x91,0x96,0xa9,0xac,0xa0]);trail.append(new)
    d=abs(old[0]-new[0])+abs(old[1]-new[1]);delta+=d
    # Non-teleporting, in-map movement constraint (ignores authorized 1–4 px strides).
    assert d<=4,(room,tier,frame,old,new)
    if new[4]==255:assert walkable(grid,(new[0],new[1])),(room,tier,frame,new)
    old=new[:2]
   row={'room':room,'tier':tier,'start':start,'end':old,'total_axis_distance':delta,'step_distance':collections.Counter(abs(a[0]-b[0])+abs(a[1]-b[1]) for a,b in zip([start]+[x[:2] for x in trail[:-1]],[x[:2] for x in trail])),'after':trail[-1]}
   row['step_distance']={str(k):v for k,v in row['step_distance'].items()};result.append(row)
   print('TIER',room,tier,'distance',delta,'hist',row['step_distance'],'end',old,'after',trail[-1],flush=True)
summary={'rom_sha256':hashlib.sha256(ROM.read_bytes()).hexdigest(),'cases':len(result),'results':result}
(R/'results/tiers.json').write_text(json.dumps(summary,indent=2));print('SUMMARY',len(result))
