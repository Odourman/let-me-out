#!/usr/bin/env python3
"""Independent original 8x9 mask oracle, 4 NPC forms across 4 rooms; genuine Gopher rasters.
Renderer can flicker, so report both no-show frames and masks; never fill missing pixels.
"""
import sys, json, time,hashlib,collections,re
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'src/tree/rom/fullgame'))
import capture
capture.record=lambda *a,**k:None
from capture import Session
from PIL import Image
from pixels import WHITE,colored,expected_mask
from aperture_audit import native_picture,TV
from map_bank import load_maps
from build import ROOT,HERE
from prove_progression import walkable
DATA=json.loads((R/'src/tree/design/NPC_REFERENCE_8x9_masks.json').read_text())['sprites'];masks=[tuple(int(b,2) for b in DATA[n]) for n in ('large_male','large_female','small_male','small_female')]
G=R/'evidence/qualify/gopher-stock';ROM=(Path(__file__).resolve().parents[1]/'rom/let-me-out.bin');out=R/'results/masks';out.mkdir(exist_ok=True)
def state(s,addrs):
 return [int(re.search(rb'= 0x([0-9a-f]+)',s.command('PEEK 0x%04x'%x))[1],16) for x in addrs]
def poke(s,d):
 for addr,v in d.items():s.command(f'POKE 0x{addr:04x} 0x{v&255:02x}')
def step(s):
 s.command('STEP FRAME');m=TV.fullmatch(s.command('TV FRAME').decode());assert m and int(m[3])==262
 return int(m[1]),int(m[2])
rows=list(load_maps(ROOT,HERE).values());result=[]
with Session([str(G),'HEADLESS',str(ROM)],'independent-original-masks',session_limit=720) as s:
 s.receive(time.monotonic()+35)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
 for room,grid in enumerate(rows):
  valid=next(((x,y) for y in range(50,130) for x in range(55,135) if walkable(grid,(x,y)) and (x-12)**2+(y-82)**2>35**2),None)
  assert valid,(room,'no legal NPC point')
  for form in range(4):
   x,y=valid
   poke(s,{0xa9:0,0xba:room,0x80:12,0x81:82,0x84:0,0x88:0,0x83:0,0xaf:0,0xb2:0,0xb3:0,0xac:3,0xa0:255,0xa1:0,0xa2:0,0xa3:0,0xa4:0,0xa6:1,0x91:x,0x96:y,0x9b:form})
   step(s)
   for frame in range(8):
    bounds=step(s);xx,yy,life,nDir=state(s,[0x91,0x96,0xa0,0x9b]);formNow=nDir&3
    img=out/f'r{room}-form{form}-f{frame}.png';s.command('SCREENSHOT '+str(img))
    rgb=native_picture(img,bounds);white=colored(rgb,WHITE)
    expected=expected_mask(masks[formNow],xx,yy+15)
    row={'room':room,'set_form':form,'render_form':formNow,'frame':frame,'npc_x':xx,'npc_y':yy,'life':life,'observed_white':len(white),'expected':len(expected),'missing':len(expected-white),'extra':len(white-expected),'bbox':(min(p[0] for p in white),min(p[1] for p in white),max(p[0] for p in white),max(p[1] for p in white)) if white else None,'path':str(img)}
    print(row['room'],form,frame,'form now',formNow,'white',len(white),'miss',row['missing'],'extra',row['extra'])
    result.append(row)
(R/'results/masks.json').write_text(json.dumps(result,indent=2));print('SUMMARY',len(result),'exact',sum(q['missing']==q['extra']==0 for q in result),'empty',sum(q['observed_white']==0 for q in result))
