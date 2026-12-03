import sys,json,hashlib
from pathlib import Path
from time import monotonic
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'rom/fullgame'))
from capture import Session,BIN,record
from replay import peek
from door_trial import controller
from scenarios import inp
from map_bank import load_maps
from build import ROOT,HERE
rom=Path(sys.argv[1])
maps=list(load_maps(ROOT,HERE).values())
def free(g,x,y):
 return 0<=x<=152 and 0<=y<=159 and all(g[yy//8][xx//4]=='.' for yy in (y,y+8) for xx in (x,x+4,x+7))
cases=[]
for m,g in enumerate(maps):
 for dx in (-1,1):
  for dy in (-1,1):
   for blocked in ('x','y'):
    found=None
    for y in range(10,157):
     for x in range(5,147):
      if not free(g,x,y):continue
      hx=free(g,x+dx,y);nx=x+dx if hx else x;vy=free(g,nx,y+dy)
      if (not hx and vy if blocked=='x' else hx and not vy):found=(m,x,y,dx,dy,nx,y+dy if vy else y,blocked);break
     if found:break
    assert found;cases.append(found)
with Session([str(BIN),'HEADLESS',str(rom.resolve())],'HEALTH-partial-diagonal',session_limit=180) as s:
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
 for m,x,y,dx,dy,ex,ey,b in cases:
  controller(s,None);s.command('STICK LEFT NOFIRE')
  for addr,val in {0x80:x,0x81:y,0xa9:0,0xac:3,0xba:m,0xb3:0,0x84:0,0x88:0,0xaf:0,0xb2:0,**{0xa0+i:0 for i in range(5)}}.items():s.command(f'POKE 0x{addr:04x} 0x{val:02x}')
  inp(s,'RIGHT' if dx>0 else 'LEFT','DOWN' if dy>0 else 'UP')
  s.command('STEP FRAME');actual=peek(s,[0x80,0x81]);assert actual==[ex,ey],(m,x,y,dx,dy,actual,ex,ey)
  tv=s.command('TV FRAME').decode();assert 'total: 262' in tv
  record('partial_axis',map=m,start=[x,y],direction=[dx,dy],blocked=b,actual=actual,total=tv)
 record('partial_axis_summary',cases=len(cases),pass_count=len(cases),directed_initial_RAM=True,actual_input=True)
