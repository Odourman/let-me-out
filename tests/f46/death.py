"""Native directed fixtures, exact masks on completed raster, no synthetic images."""
import argparse,hashlib,sys,subprocess
from pathlib import Path
from time import monotonic
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'rom/fullgame'))
from capture import Session,BIN,record
from replay import peek
from aperture_audit import native_picture,TV
from pixels import colored,expected_mask,YELLOW,WHITE,BROWN
from map_bank import load_maps
from build import ROOT,HERE
from prove_progression import walkable
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('out',type=Path);a=p.parse_args()
rom=a.rom.resolve();out=a.out.resolve();out.mkdir(parents=True,exist_ok=False)
maps=list(load_maps(ROOT,HERE).values())
E=(0,0,0x24,0x18,0x3c,0x18,0x24,0,0)
L=(0,0x42,0x24,0x18,0xa5,0x18,0x24,0x42,0)
red=None;counts=Counter();frames=0
def input_for(s,fire=False,right=False):
 for k in ('UP','DOWN','LEFT','RIGHT'):s.command('STICK LEFT '+('RIGHT' if k=='RIGHT' and right else 'NO'+k))
 s.command('STICK LEFT '+('FIRE' if fire else 'NOFIRE'))
def state(s):return peek(s,range(0x80,0xbb))
def v(q,addr):return q[addr-0x80]
def poke(s,d):
 for addr,val in d.items():s.command(f'POKE 0x{addr:04x} 0x{val:02x}')
def step(s,label,check=True,snap=False):
 global frames
 old=state(s);s.command('STEP FRAME');q=state(s);frames+=1
 b=TV.fullmatch(s.command('TV FRAME').decode());assert b
 total=int(b[3]);counts[total]+=1
 if check:assert total==262,(label,total)
 rgb=None
 if snap:
  img=out/f'{frames:04d}-{label}.png';s.command(f'SCREENSHOT {img}')
  rgb=native_picture(img,(int(b[1]),int(b[2])))
 record('frame',label=label,frame=frames,before=old,after=q,scanlines=total)
 return q,rgb
def fixture(s,room,x,y,lives):
 input_for(s)
 poke(s,{0xa9:0,0xba:room,0x80:x,0x81:y,0x84:0,0x88:0,0x83:0,0xaf:0,0xb2:0,0xb3:0,0xac:lives,0xa0:0,0xa1:0,0xa2:0,0xa3:0,0xa4:0,0xaa:100,0xab:0,0xae:0,0xa6:1})
 step(s,'fixture')
def redmask(rgb,m,label):
 global red
 cs=Counter(rgb[y*160+x] for x,y in m)
 assert len(cs)==1,(label,cs)
 c=next(iter(cs));assert c[0]>c[1]+20 and c[0]>c[2]+20,(label,c)
 if red is None:red=c
 assert c==red,(label,c,red)
 return c
def anchor(q,xaddr,yaddr):return v(q,xaddr),v(q,yaddr)
def choose(rows):
 # legal target and adjacent legal shot approach, player far away in Y
 legal=[(x,y) for y in range(24,145) for x in range(12,145) if walkable(rows,(x,y))]
 p=next(p for p in legal if any(abs(q[1]-p[1])>=24 for q in legal))
 t=next((x,y) for x,y in legal if abs(y-p[1])>=24 and rows[y//8][(x-1)//4]=='.')
 return p,t
def boot(s):
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 input_for(s,True);s.command('STEP FRAME');input_for(s);s.command('STEP FRAME')
def assert_live(rgb,q,white=False):
 # Yellow must exist at the living player location; preserve all actual living palettes.
 px,py=anchor(q,0x80,0x81)
 assert any(rgb[(py+13+y)*160+px+x]==YELLOW for y in range(9) for x in range(8)),('yellow',px,py)
 if white:
  assert colored(rgb,WHITE),('white',q)
npcframes=playerframes=resetcases=0
record('identity',sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),scope='directed geometry, actual collision and renderer')
with Session([str(BIN),'HEADLESS',str(rom)],'f45-deaths',session_limit=720) as s:
 boot(s)
 for room,rows in enumerate(maps):
  (px,py),(tx,ty)=choose(rows)
  fixture(s,room,px,py,3)
  # first-substep kill at actual target anchor; carrier death must drop key exactly once.
  poke(s,{0xa0:255,0x91:tx,0x96:ty,0x9b:0,0x84:1,0x85:tx-1,0x86:ty,0x87:8,0xae:0})
  q,_=step(s,'android-hit')
  assert v(q,0xa0)==24 and v(q,0x84)==0 and v(q,0xaf)==0,(room,q)
  for n in range(24,0,-1):
   old=q;q,rgb=step(s,f'android-{room}-{n}',snap=True)
   assert v(old,0xa0)==n and v(q,0xa0)==n-1,(room,n,q)
   m=expected_mask(E if n>=13 else L,tx,ty+13)
   redmask(rgb,m,('android',room,n))
   assert colored(rgb,red)==m,('android-red-extra',room,n,len(colored(rgb,red)^m))
   assert_live(rgb,old)
   if n>1:assert v(q,0xaf)==0
   else:assert v(q,0xaf)==1 and anchor(q,0xb0,0xb1)==(tx,ty),q
   npcframes+=1
  # Each life count and room bank, actual contact after legal overlapping fixture.
  for lives in (3,2,1):
   fixture(s,room,px,py,lives)
   poke(s,{0x88:1,0x91:px,0x96:py,0xa0:255,0xa6:1,0x84:0,0xaf:1,0xb0:px,0xb1:py})
   q,_=step(s,'player-contact')
   assert v(q,0xac)==lives-1 and v(q,0xb3)==26 and v(q,0xaf)==1 and v(q,0x84)==0,(room,lives,q)
   deathpos=anchor(q,0x80,0x81);score=q[42:44]
   input_for(s,True,True)
   for n in range(26,2,-1):
    old=q;q,rgb=step(s,f'player-{room}-{lives}-{n}',snap=True)
    assert v(old,0xb3)==n,(room,lives,n,old)
    assert v(q,0xac)==lives-1 and q[42:44]==score,(room,lives,n,q)
    m=expected_mask(E if n>=15 else L,*[deathpos[0],deathpos[1]+13])
    redmask(rgb,m,('player',room,lives,n))
    assert colored(rgb,red)==m,('player-red-extra',room,lives,n,len(colored(rgb,red)^m))
    assert not colored(rgb,YELLOW)&m,('yellow-explosion',room,lives,n)
    if n>3:
     assert v(q,0xb3)==n-1 and anchor(q,0x80,0x81)==deathpos and v(q,0x84)==0 and v(q,0xaf)==1,(n,q)
    else:
     assert v(q,0xb3)==(2 if lives==1 else 0),q
    playerframes+=1
   if lives==1:
    for _ in range(5):q,rgb=step(s,'held-fire-gameover',snap=True);assert v(q,0xac)==0 and v(q,0xb3)==2 and not colored(rgb,red),q
    input_for(s);step(s,'release');input_for(s,True);q,_=step(s,'restart')
    assert v(q,0xac)==3 and v(q,0xb3)==0 and q[42:44]==[0,0],q
   input_for(s)
  # Reset during both phases including last life.
  for delay in (2,15):
   fixture(s,room,px,py,1)
   poke(s,{0x88:1,0x91:px,0x96:py,0xa0:255,0xa6:1})
   q,_=step(s,'reset-contact');assert v(q,0xb3)==26
   for _ in range(delay):step(s,'pre-reset')
   s.command('PANEL HOLD RESET');q,_=step(s,'reset-held');s.command('PANEL RELEASE RESET');q,_=step(s,'reset-release')
   assert v(q,0xac)==3 and v(q,0xb3)==0 and q[42:44]==[0,0],q
   resetcases+=1
 # Simultaneous carrier kill and actual lethal contact on last life: both
 # animation timers reach zero; no pickup or extra score while dying.
 for room,rows in enumerate(maps):
  (px,py),(tx,ty)=choose(rows)
  fixture(s,room,px,py,1)
  poke(s,{0x88:1,0x91:tx,0x96:ty,0xa0:255,0x9b:0,0x92:px,0x97:py,0xa1:255,0x9c:0,0xa6:2,0x84:1,0x85:tx-1,0x86:ty,0x87:8,0xae:0})
  q,_=step(s,'simultaneous-contact-kill')
  assert v(q,0xac)==0 and v(q,0xb3)==26 and v(q,0xa0)==24 and v(q,0xaf)==0,(room,q)
  deathpos=anchor(q,0x80,0x81);score=q[42:44]
  for n in range(26,2,-1):
   old=q;q,rgb=step(s,f'simultaneous-{room}-{n}',snap=True)
   assert v(old,0xb3)==n and v(old,0xa0)==n-2 and v(q,0xac)==0 and q[42:44]==score,(room,n,q)
   m=expected_mask(E if n>=15 else L,deathpos[0],deathpos[1]+13)
   t=expected_mask(E if n>=15 else L,tx,ty+13)
   redmask(rgb,m,('simultaneous-player',room,n))
   assert m<=colored(rgb,red) and colored(rgb,red)<=m|t,(room,n)
   if n>3:assert v(q,0xa0)==n-3 and v(q,0xaf)==0
   else:assert v(q,0xa0)==0 and v(q,0xb3)==2 and v(q,0xaf)==1 and anchor(q,0xb0,0xb1)==(tx,ty),q
  record('simultaneous_summary',room=room,frames=24,carrier_drop=True,score=score,life=0)
record('f45_summary',npc_frames=npcframes,player_frames=playerframes,reset_cases=resetcases,red_rgb=red,frames=frames,scanlines=dict(counts))
