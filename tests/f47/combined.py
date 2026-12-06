"""Legal-box adversarial endpoint fixtures, actual frozen ROM; initial RAM injection."""
import sys,json,re,random,hashlib
from pathlib import Path
from time import monotonic
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'rom/fullgame'))
from capture import Session,BIN,record
from replay import peek
from door_trial import controller
from map_bank import load_maps
from build import ROOT,HERE
from prove_progression import walkable
rom=Path(sys.argv[1]).resolve();data=rom.read_bytes();sy={p[0]:int(p[1],16) for l in (rom.parent/'video.sym').read_text().splitlines() if len(p:=l.split())>=2 and re.fullmatch('[0-9a-f]{4}',p[1])};rng=random.Random(7376875976);rows=[];cases=0
maps=list(load_maps(ROOT,HERE).values())
record('identity',sha256=hashlib.sha256(data).hexdigest(),kind='RAM-injected legal four-live actor boxes, actual diagonal input or launch')
with Session([str(BIN),'HEADLESS',str(rom)],'budget-fixtures',session_limit=600) as s:
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');controller(s,None)
 s.command(f'BREAK PC 0x{sy["Frame"]:04x}');s.command('RUN');s.command('CLEAR BREAKS')
 for room,g in enumerate(maps):
  legal=[(x,y) for y in range(8,160) for x in range(4,149) if walkable(g,(x,y))]
  for tier in (0,3,7,11):
   for clock in (0,19,37,59):
    for kind in ('crowd-diagonal','spread-diagonal','crowd-launch','spread-launch'):
     chosen=[]
     pool=sorted(legal,key=lambda q:(q[1],q[0])) if kind.startswith('crowd') else rng.sample(legal,len(legal))
     for q in pool:
      if all(abs(q[0]-x)>=9 or abs(q[1]-y)>=10 for x,y in chosen):chosen.append(q)
      if len(chosen)==6:break
     assert len(chosen)==6
     # five living actors, hidden carrier key, no overlap with player
     d={0x80:chosen[0][0],0x81:chosen[0][1],0x82:8,0x88:1,0x90:clock,0xa9:tier,0xac:3,0xa6:1,0xba:room,0xaf:0,0xae:3,0xb0:chosen[5][0],0xb1:chosen[5][1],0xb2:0,0xb3:0,0x84:int(kind.endswith('diagonal')),0x85:chosen[0][0],0x86:chosen[0][1]+4,0x87:8,0x83:0}
     for i in range(5):d.update({0xa0+i:255 if i<4 else 0,0x91+i:chosen[i+1][0],0x96+i:chosen[i+1][1],0x9b+i:(i%4)*4})
     for ad,v in d.items():s.command(f'POKE 0x{ad:04x} 0x{v:02x}')
     for b in ('LEFT','RIGHT','UP','DOWN','FIRE'):s.command('STICK LEFT NO'+b)
     s.command('STICK LEFT RIGHT')
     s.command('STICK LEFT DOWN')
     if kind.endswith('launch'):s.command('STICK LEFT FIRE')
     start=peek(s,range(0x80,0xc0));pending={sy[k]:k for k in ('WaitBlank','Overscan','Frame')}
     for pc in pending:s.command(f'BREAK PC 0x{pc:04x}')
     for _ in range(40):
      s.command('RUN');cpu=s.command('CPU').decode();tv=s.command('TV').decode();pc=int(re.search(r'PC=([0-9a-f]+)',cpu,re.I)[1],16)
      if pc not in pending:continue
      off=pc&4095;actual=bytes(peek(s,range(pc,pc+6)))
      if actual not in (data[off:off+6],data[12288+off:12288+off+6]):continue
      phase=pending.pop(pc)
      if phase=='Frame':break
      timer=s.command('RIOT TIMER').decode();m=re.search(r'INTIM=0x([\da-f]+) remn=0x([\da-f]+).*TIMINT=(\w+)',timer,re.I);assert m
      v,r=int(m[1],16),int(m[2],16);row=dict(room=room,tier=tier,clock=clock,kind=kind,phase=phase,tv=tv,timer=timer,until_zero=(v-1)*64+r if v else 0,until_underflow=v*64+r,expired=m[3]=='true',ram=peek(s,range(0x80,0xc0)),initial=start);rows.append(row);record('budget_fixture',**row)
      s.command('CLEAR BREAKS')
      for p in pending:s.command(f'BREAK PC 0x{p:04x}')
     else:raise RuntimeError('limit')
     s.command('CLEAR BREAKS');total=s.command('TV FRAME').decode();assert 'total: 262' in total,(room,tier,clock,kind,total)
     cases+=1
assert not any(r['expired'] for r in rows),[r for r in rows if r['expired']]
record('f461_combined_summary',cases=cases,points=len(rows),minima={p:min(r['until_zero'] for r in rows if r['phase']==p) for p in ('WaitBlank','Overscan')},expired=sum(r['expired'] for r in rows))
