import sys,json,re,hashlib,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'rom/fullgame'))
from capture import Session,BIN,record
from replay import peek
from aperture_audit import native_picture,TV
from pixels import YELLOW,WHITE,BROWN,colored,expected_mask
from map_bank import load_maps
from build import ROOT,HERE
from prove_progression import walkable
build=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]).resolve();out.mkdir(exist_ok=True)
rom=build/'let-me-out.bin';sy={p[0]:int(p[1],16) for l in (build/'video.sym').read_text().splitlines() if len(p:=l.split())>=2 and re.fullmatch('[0-9a-f]{4}',p[1])};pm=list(rom.read_bytes()[sy['PlayerMask']-0xf000:sy['PlayerMask']-0xf000+9]);maps=list(load_maps(ROOT,HERE).values());counts={};cases=[]
for room,g in enumerate(maps):
 for y in range(153,160):
  legal=[x for x in range(4,149) if walkable(g,(x,y))]
  if not legal:continue
  # known witness and representative left/middle/right legal positions, same bitmap phases and door states
  chosen=sorted(set([legal[0],legal[len(legal)//2],legal[-1]]+([35] if 35 in legal else [])))
  for x in chosen:
   for aim in (8,136):
    for door in (0,1):cases.append((room,x,y,aim,door))
with Session([str(BIN),'HEADLESS',str(rom)],'bottom',session_limit=300) as s:
 s.receive(time.monotonic()+30)
 for i in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE')
 s.command(f'BREAK PC 0x{sy["Frame"]:04x}');s.command('RUN')
 for i,(room,x,y,aim,door) in enumerate(cases):
  d={0x80:x,0x81:y,0x82:aim,0x84:0,0x88:0,0x90:i%60,0xa9:0,0xac:3,0xba:room,0xaf:2 if door else 0,0xb2:door,0xb3:0,**{0xa0+j:0 for j in range(5)}}
  for ad,v in d.items():s.command(f'POKE 0x{ad:04x} 0x{v:02x}')
  s.command('RUN');tv=TV.fullmatch(s.command('TV FRAME').decode());assert tv and int(tv[3])==262,(i,tv)
  path=out/'capture.png';s.command(f'SCREENSHOT {path}')
  rgb=native_picture(path,(int(tv[1]),int(tv[2])));expect=expected_mask([int(f'{b:08b}'[::-1],2) for b in pm] if aim&128 else pm,x,y+13);actual=colored(rgb,YELLOW);extra=actual-expect;missing=expect-actual
  row=dict(case=i,room=room,xy=[x,y],aim=aim,door=door,extra=sorted(extra),missing=sorted(missing),hash=hashlib.sha256(bytes(c for px in rgb for c in px)).hexdigest())
  record('pixel_case',**row)
  if extra or missing or (room==1 and x==35 and y==159 and aim==8):(out/f'{i:03}.png').write_bytes(path.read_bytes())
  counts['extra']=counts.get('extra',0)+len(extra);counts['missing']=counts.get('missing',0)+len(missing)
 s.command('CLEAR BREAKS')
record('bottom_summary',cases=len(cases),**counts)
