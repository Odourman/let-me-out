#!/usr/bin/env python3
"""Independent F466 D 8x9 NPC mask comparison with approved animation variants.
Expected sprite bits originate from original project art inputs, NOT generated video.asm.
Observe renderer state *before* each emitted frame; allow alternating legal gait phases,
flag off-frames and non-attributable whites, and retain every negative measurement.
"""
import sys, json, time,hashlib,collections,re
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'src/tree/rom/fullgame'))
import capture
capture.record=lambda *a,**k:None
from capture import Session
from pixels import WHITE,colored,expected_mask
from aperture_audit import native_picture,TV
from map_bank import load_maps
from build import ROOT,HERE
from prove_progression import walkable
meta=json.loads((R/'src/tree/rom/fullgame/aggression_gait.json').read_text());phases=meta['phases']
phases[0]=json.loads((R/'src/tree/rom/fullgame/animation_polish_v3.json').read_text())['large_male']
G=R/'evidence/qualify/gopher-stock';ROM=(Path(__file__).resolve().parents[1]/'rom/let-me-out.bin');out=R/'results/masks-correct';out.mkdir(exist_ok=True)
def state(s,addresses):
 return [int(re.search(rb'= 0x([0-9a-f]+)',s.command('PEEK 0x%04x'%x))[1],16) for x in addresses]
def poke(s,d):
 for addr,v in d.items():s.command(f'POKE 0x{addr:04x} 0x{v&255:02x}')
def step(s):
 s.command('STEP FRAME');m=TV.fullmatch(s.command('TV FRAME').decode());assert m and int(m[3])==262
 return int(m[1]),int(m[2])
rows=list(load_maps(ROOT,HERE).values());result=[]
with Session([str(G),'HEADLESS',str(ROM)],'independent-approved-masks',session_limit=720) as s:
 s.receive(time.monotonic()+35)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
 for room,grid in enumerate(rows):
  valid=next(((x,y) for y in range(45,133) for x in range(55,135) if walkable(grid,(x,y)) and (x-12)**2+(y-82)**2>35**2),None)
  assert valid
  for form in range(4):
   x,y=valid
   poke(s,{0xa9:0,0xba:room,0x80:12,0x81:82,0x84:0,0x88:0,0x83:0,0xaf:0,0xb2:0,0xb3:0,0xac:3,0xa0:255,0xa1:0,0xa2:0,0xa3:0,0xa4:0,0xa6:1,0x91:x,0x96:y,0x9b:form<<2})
   step(s)
   for frame in range(12):
    xx,yy,life,nDir=state(s,[0x91,0x96,0xa0,0x9b])
    bounds=step(s);postx,posty,postlife,postdir=state(s,[0x91,0x96,0xa0,0x9b])
    img=out/f'r{room}-form{form}-f{frame}.png';s.command('SCREENSHOT '+str(img))
    rgb=native_picture(img,bounds);white=colored(rgb,WHITE)
    formNow=(nDir>>2)&3
    variants=[expected_mask(shape,xx,yy+13) for shape in phases[formNow]]
    diffs=[(len(v-white),len(white-v)) for v in variants]
    full=any(m==0 and e==0 for m,e in diffs)
    q={'room':room,'set_form':form,'render_form':formNow,'frame':frame,'npc_before':[xx,yy,life,nDir],'npc_after':[postx,posty,postlife,postdir],'observed_white':len(white),'candidate_error_counts':diffs,'exact_phase':next((k for k,(m,e) in enumerate(diffs) if m==e==0),None),'no_white':not white,'image':str(img)}
    result.append(q)
    print('r',room,'f',form,'frame',frame,'forms',formNow,'white',len(white),'err',diffs,'exact',full,flush=True)
(R/'results/masks-correct.json').write_text(json.dumps(result,indent=2));print('SUMMARY',len(result),'exact',sum(q['exact_phase'] is not None for q in result),'empty',sum(q['no_white'] for q in result),'unmatched',sum(q['exact_phase'] is None for q in result))
