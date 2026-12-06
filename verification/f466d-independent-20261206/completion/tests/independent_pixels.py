#!/usr/bin/env python3
"""Independent F466 D TIA screenshot boundary oracle from original DOOR_ROWS and palettes.
Synthetic room states only; screenshots physically rendered by stock Gopher v0.57.2.
"""
import sys,json,time,re,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'src/tree/rom/fullgame'))
import capture
capture.record=lambda *a,**k:None
from capture import Session
from aperture_audit import native_picture,TV
from pixels import BROWN,WHITE,YELLOW,colored,expected_mask
from build import DOOR_ROWS
from map_bank import load_maps
from build import ROOT,HERE
ROM=(Path(__file__).resolve().parents[1]/'rom/let-me-out.bin');G=R/'evidence/qualify/gopher-stock';out=R/'results/pixels';out.mkdir(exist_ok=True)
assert hashlib.sha256(ROM.read_bytes()).hexdigest()=='c0e7e27c2ed8aacceac49d2e88a695027afb6ee0483f5e64ea76f31cfdf6a3b9'
def peek(s,addresses):
 values=[]
 for addr in addresses:
  m=re.search(rb'= 0x([0-9a-f]+)',s.command('PEEK 0x%04x'%addr));assert m;values.append(int(m[1],16))
 return values
def poke(s,dct):
 for adr,val in dct.items():s.command('POKE 0x%04x 0x%02x'%(adr,val&255))
def step(s):
 s.command('STEP FRAME');msg=s.command('TV FRAME').decode();m=TV.fullmatch(msg);assert m,msg
 assert int(m[3])==262,msg
 return(int(m[1]),int(m[2]))
result=[]
with Session([str(G),'HEADLESS',str(ROM)],'independent-f466-graphics',session_limit=1000) as s:
 s.receive(time.monotonic()+35)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
 for room in range(4):
  for unlocked in [False,True]:
   for pose in ['stand','shot','death']:
    for key in ['LEFT','RIGHT','UP','DOWN','FIRE']:s.command('STICK LEFT NO'+key)
    t=159 if room&1 else 8
    poke(s,{0xa9:0,0xba:room,0x80:74,0x81:t,0x84:0,0x88:0,0x83:0,0xaf:2 if unlocked else 0,0xb2:1 if unlocked else 0,0xb3:0,0xac:3,0xa0:0,0xa1:0,0xa2:0,0xa3:0,0xa4:0,0xaa:100,0xab:0})
    step(s)
    if pose=='shot':poke(s,{0x84:1,0x85:75,0x86:t+10,0x87:8})
    if pose=='death':poke(s,{0xac:0,0xb3:26})
    # No player covers wall reference after death? image still red inside.
    for _ in range(2):bounds=step(s)
    label=f'r{room}-open{int(unlocked)}-{pose}'
    path=out/(label+'.png');s.command('SCREENSHOT '+str(path));rgb=native_picture(path,bounds)
    brown=colored(rgb,BROWN)
    want=set()
    for y in list(range(8))+list(range(168,176)):
     isdoor=(y>=168)==bool(room&1);mask=(DOOR_ROWS[y%8]&(0x0f if unlocked else 255)) if isdoor else 255
     for x in range(160):
      tile=min(x,159-x)//4
      if tile<12 or mask&(1<<(tile-12)):want.add((x,y+13))
    found={xy for xy in brown if 13<=xy[1]<21 or 181<=xy[1]<189}
    miss=want-found;extra=found-want
    q={'room':room,'open':unlocked,'pose':pose,'scanlines':262,'pixel_expected':len(want),'pixel_brown_found':len(found),'missing':len(miss),'extra':len(extra),'missing_coords':sorted(miss)[:32],'extra_coords':sorted(extra)[:32],'image':str(path)}
    result.append(q);print(label,q['missing'],q['extra'],q['pixel_brown_found'],flush=True)
(R/'results/pixels.json').write_text(json.dumps(result,indent=2))
print('TOTAL',len(result),'mismatch',sum(x['missing']+x['extra'] for x in result))
