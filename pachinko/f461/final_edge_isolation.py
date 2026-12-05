"""Read-only lower-edge replay + instruction/actual register-write trace. Fixture mode separate."""
import sys,json,gzip,hashlib,re
from pathlib import Path
from time import monotonic
from capture import Session,BIN,record
from replay import peek
from phase import symbols
from aperture_audit import native_picture,TV
from f43_oracle import player_mask43
from pixels import YELLOW,expected_mask,colored
rom,src,out=map(Path,sys.argv[1:4]);mode=sys.argv[4]
out.mkdir(parents=True,exist_ok=True)
sha=hashlib.sha256(rom.read_bytes()).hexdigest()
assert sha in ('df1ff4137367feed9d83ac02d6e424190db39fd19790b7b66f7190407c2454e2','3856427a9eba945fe8fd6b5658c7bb822a0560afdaecd09cf74872dfb9c5bf31','6279503994dad144e66c9ac84c02afa483b74622c8126d65fd5278b670abef2e')
sy=symbols(rom.with_name('video.sym'));sy3=symbols(rom.with_name('room-video.sym'))
orig=[json.loads(l) for l in (src/'frames/public-states.jsonl').read_text().splitlines()]
origpix=[json.loads(l) for l in (src/'frames/frames.jsonl').read_text().splitlines()]
commands=[bytes.fromhex(r['hex']).decode().rstrip('\x04') for r in map(json.loads,gzip.decompress((src/'raw.log.gz').read_bytes()).splitlines()) if r['event']=='tx']
assert commands[:2]==['BREAK PC 0x'+sy['Frame'],'RUN']
steps=[];buf=[]
for cmd in commands[2:]:
 if cmd.startswith('STICK LEFT '):buf.append(cmd)
 elif cmd=='RUN':steps.append(buf);buf=[]
assert len(steps)==len(orig)==1624
(out/'controller-frames.json').write_text(json.dumps(steps[:393],indent=2))
def capture(s,n,st,trace):
 r=TV.fullmatch(s.command('TV FRAME').decode());assert r
 pic=out/f'{n:05d}.png';s.command('SCREENSHOT '+str(pic))
 rgb=native_picture(pic,(int(r[1]),int(r[2])))
 mask=expected_mask(player_mask43(st[2],st[3],st[0x1a]),st[0],st[1]+13)
 yellow=colored(rgb,YELLOW);shot={(st[5],st[6]+13)} if st[4] else set()
 d=dict(frame=n,raster=int(r[3]),room=st[0x3a],player=st[:2],shot=st[4],aim=st[2],pressed=st[3],moved=st[0x1a],extra=sorted(yellow-mask-shot),missing=sorted(mask-yellow),rgbsha=hashlib.sha256(bytes(c for px in rgb for c in px)).hexdigest())
 record('pixel',**d);return d
def tail(s,n,st):
 # Break at the final interior plain row's beginning, then observe actual
 # writes through first bottom row. Bank-validated using debugger result.
 sv=sy3 if st[0x3a]>=2 else sy
 s.command('CLEAR BREAKS');s.command('BREAK PC 0x'+sv['BottomBorder'])
 r=s.command('RUN').decode();assert 'break on PC' in r
 s.command('CLEAR BREAKS')
 trace=[]
 for i in range(120):
  beam=s.command('TV').decode().strip();cpu=s.command('CPU').decode().strip();prompt=s.last_prompt
  a=int(re.search(r'A=([0-9a-f]{2})',cpu)[1],16)
  row=dict(frame=n,i=i,beam=beam,cpu=cpu,prompt=prompt,cartridge=s.command('CARTRIDGE').decode().strip())
  if i==0:row['ram']=peek(s,range(0x80,0x100));row['tia_hmove']=s.command('TIA HMOVE').decode().strip()
  # CPU data A/X/Y plus actual executed store address and post-instruction beam.
  s.command('STEP INSTRUCTION');row['after_beam']=s.command('TV').decode().strip()
  if re.search(r'\bst[axy]\s+(?:GRP[01]|COLUP[01]|REFP[01]|ENAM0|WSYNC|PF[012]|VBLANK)\b',prompt,re.I):record('tia_write',**row)
  trace.append(row)
  if i>0 and int(re.search(r'SL=(\d+)',beam)[1])>=213:break
 (out/f'tail-{n}.json').write_text(json.dumps(trace,indent=2))
 s.command('BREAK PC 0x'+sv['Frame']);s.command('RUN')
results=[];firstdiff=None
with Session([str(BIN),'HEADLESS',str(rom)],'pachinko-edge',session_limit=720) as s:
 s.receive(monotonic()+30);assert 'v0.57.2' in s.command('VERSION REVISION').decode()
 assert s.command('CARTRIDGE MAPPER').decode().strip()=='F6'
 s.command('BREAK PC 0x'+sy['Frame']);s.command('RUN')
 if mode=='natural':
  for n,controls in enumerate(steps[:393],1):
   for c in controls:s.command(c)
   st=peek(s,range(0x80,0x100))
   pd={k:st[int(k)-0x80] for k in orig[n-1]}
   if pd!=orig[n-1] and firstdiff is None:firstdiff=n
   if sha.startswith('df1ff'):assert pd==orig[n-1],(n,pd,orig[n-1])
   if n in (369,370):tail(s,n,st)
   else:s.command('RUN')
   if n>=368:
    d=capture(s,n,st,None);results.append(d)
    if sha.startswith('df1ff'):assert d['rgbsha']==origpix[n-1]['raw_sha256'],n
 else:
  # Public state fixture taken from same natural image. Explicit injection;
  # preserve renderer scratch and stack, and require observed state readback.
  fixture=orig[369]
  for room in (1,3):
   for x in (4,8,12,76):
    for pose in ('stand','run0'):
     for shot in (0,1):
      vals={int(k):v for k,v in fixture.items()}
      vals.update({0xba:room,0x80:x,0x81:159,0x82:8,0x83:0,0x9a:int(pose=='run0'),0x84:shot,0x85:110,0x86:150,0x87:8,0xb3:0,0xa9:0,0xac:3})
      for ad,v in sorted(vals.items()):s.command(f'POKE 0x{ad:04x} 0x{v:02x}')
      st=peek(s,range(0x80,0x100));assert all(st[k-0x80]==v for k,v in vals.items())
      n=10000+len(results)
      if x==4 and pose=='stand' and shot==0:tail(s,n,st)
      else:s.command('RUN')
      d=capture(s,n,st,None);d['fixture']=dict(room=room,x=x,pose=pose,shot=shot);results.append(d)
 s.command('CLEAR BREAKS')
d=dict(sha=sha,mode=mode,first_public_state_divergence=firstdiff,results=results)
(out/'summary.json').write_text(json.dumps(d,indent=2));record('edge_summary',**d)
