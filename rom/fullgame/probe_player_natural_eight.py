"""Controller-only gait regression from natural cold boot: no synthetic RAM fixtures."""
import argparse,hashlib
from pathlib import Path
from time import monotonic
from collections import Counter
from capture import BIN,Session,record
from replay import peek
from aperture_audit import native_picture,TV
from pixels import YELLOW,colored,expected_mask
from animation_oracle import player_mask,ENABLED
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('out',type=Path);a=p.parse_args()
assert ENABLED
a.out.mkdir(parents=True,exist_ok=False);out=a.out.resolve()
dirs={'R':(1,0,8),'L':(-1,0,4),'D':(0,1,2),'U':(0,-1,1),'RU':(1,-1,9),'RD':(1,1,10),'LU':(-1,-1,5),'LD':(-1,1,6)}
names={'R':'RIGHT','L':'LEFT','D':'DOWN','U':'UP'}
counts=Counter();seen=Counter();phase_counts=Counter()
record('identity',sha256=hashlib.sha256(a.rom.read_bytes()).hexdigest(),controller_only=True)
with Session([str(BIN),'HEADLESS',str(a.rom.resolve())],'natural-player-eight',session_limit=180) as s:
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
 def input_for(d='',fire=False):
  for k,v in names.items():s.command('STICK LEFT '+('' if k in d else 'NO')+v)
  s.command('STICK LEFT '+('FIRE' if fire else 'NOFIRE'))
 def state():return peek(s,[0x80,0x81,0x82,0x84,0x85,0x86,0x87,0xba,0xac,0xa9,0xb3])
 def check(name,kind,i,expect):
  old=state();s.command('STEP FRAME');new=state();b=TV.fullmatch(s.command('TV FRAME').decode());assert b
  counts[int(b[3])]+=1
  assert int(b[3])==262,(name,kind,i,b.groups())
  assert old[7:]==new[7:] and old[8]==3 and old[10]==0,(old,new)
  x,y,aim,shot,bx,by,*_=old;dx=new[0]-x;dy=new[1]-y
  im=out/f'{name}-{kind}-{i}.png';s.command(f'SCREENSHOT {im}')
  yellow=colored(native_picture(im,(int(b[1]),int(b[2]))),YELLOW)
  mask=expected_mask(player_mask(aim),x,y+13);missile={(bx,by+13)} if shot else set()
  missing=len(mask-yellow);extra=len(yellow-mask-missile);dist=abs(dx)+abs(dy)
  record('player_frame',name=name,kind=kind,i=i,before=old,after=new,dx=dx,dy=dy,missing=missing,extra=extra,phase=aim>>7)
  assert (dx,dy)==expect and new[2]>>4==(((aim>>4)+dist)&15) and not missing and not extra,(name,kind,i,old,new,expect,missing,extra)
  seen[kind]+=1;phase_counts[f'{name}:{aim>>7}']+=1
  if kind=='fire' and i==0:assert new[6]==dirs[name][2],(old,new)
 # A compact 8-pixel closed route at the ordinary left-side spawn.
 for name in ['R','L','D','U','RU','LD','RD','LU']:
  input_for(name)
  for i in range(8):check(name,'free',i,dirs[name][:2])
  input_for()
  for i in range(2):check(name,'idle',i,(0,0))
 input_for('L')
 # Player begins at X12 and the first legal X at the left wall is 4.
 for i in range(8):check('L','approach-wall',i,(-1,0))
 for i in range(4):check('L','blocked',i,(0,0))
 input_for('R',True)
 for i in range(3):check('R','fire',i,(0,0))
 input_for()
 check('R','released',0,(0,0))
 record('natural_player_summary',directions=8,counts=dict(seen),phases=dict(phase_counts),raster=dict(counts),status='controller-only physical route')
