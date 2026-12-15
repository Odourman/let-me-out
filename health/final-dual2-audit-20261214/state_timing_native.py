"""Stock Gopher real controller replay; first PC hit per frame, no POKE."""
import json,re,sys,time,collections,hashlib
from pathlib import Path
import capture
capture.record=lambda *a,**k:None
from capture import Session
from replay import peek
rom=Path(sys.argv[1]).resolve();exe=Path(sys.argv[2]).resolve();history=Path(sys.argv[3]);out=Path(sys.argv[4]);out.mkdir(exist_ok=False);limit=int(sys.argv[5])
assert hashlib.sha256(rom.read_bytes()).hexdigest()=='34af246f12042807bc3ebc82d20a3e0a2751a081b12f0d242c1df6b70f5fc64b'
commands=[]
for line in history.open():
 r=json.loads(line)
 if r.get('event')=='tx':
  cmd=bytes.fromhex(r['hex']).decode().rstrip('\x04')
  if cmd.startswith('STICK LEFT ') or cmd=='STEP FRAME':commands.append(cmd)
breaks=[('menu_wait',0xf746,1),('wait',0xf107,0),('wait',0xf107,3),('overscan',0xf280,0),('overscan',0xf280,3),('death_hold',0xf8ce,2),('commit_exit',0xf2ad,2),('reset_game',0xf0d5,2)]
rows=[];counts=collections.Counter();frames=0
with Session([str(exe),'HEADLESS',str(rom)],'state-timing-native',session_limit=1200) as s:
 s.receive(time.monotonic()+30);assert s.command('CARTRIDGE MAPPER').decode().strip()=='F6'
 for cmd in commands:
  if frames>=limit:break
  if cmd!='STEP FRAME':s.command(cmd);continue
  target=frames+1;seen=set();events=[]
  for _ in range(25):
   s.command('CLEAR BREAKS')
   for name,pc,bank in breaks:
    if (pc,bank) not in seen:s.command(f'BREAK PC 0x{pc:04x} & BANK {bank}')
   s.command(f'BREAK FR {target}');reply=s.command('RUN').decode();cpu=s.command('CPU').decode().strip();tv=s.command('TV').decode().strip()
   m=re.search(r'PC=([0-9a-f]+).*SP=([0-9a-f]+)',cpu,re.I);pc,sp=[int(v,16) for v in m.groups()];fr=int(re.search(r'FR=(\d+)',tv)[1]);
   if fr==target:break
   candidates=[(name,p,b) for name,p,b in breaks if p==pc and (p,b) not in seen]
   assert candidates,(reply,cpu,tv,target,seen)
   # PC addresses in this list are bank-distinct except video mirrors; infer bank from hit reply.
   m=re.search(r'BANK\s*(?:=|->|:)?\s*([0-3])',reply,re.I);bank=int(m[1]) if m else None
   if bank is None and len(candidates)>1:
    # video banks execute the same target; disable both mirror hits for this frame.
    name=candidates[0][0]
    for _,p,b in candidates:seen.add((p,b))
   else:
    selected=next((x for x in candidates if x[2]==bank),candidates[0]);name,p,b=selected;seen.add((p,b))
   timer=s.command('RIOT TIMER').decode().strip();q=re.search(r'INTIM=0x([\da-f]+) remn=0x([\da-f]+).*TIMINT=(\w+)',timer,re.I);assert q,timer
   v,rem=int(q[1],16),int(q[2],16);event={'name':name,'pc':hex(pc),'sp':sp,'tv':tv,'timer':timer,'underflow':None if q[3].lower()=='true' else v*64+rem,'expired':q[3].lower()=='true'};events.append(event);counts[name]+=1
  else:raise AssertionError(('too many stops',target,events))
  raster=int(s.command('TV FRAME').decode().split('total: ')[1]);state=peek(s,[0xa9,0xac,0xb3,0xba]);frames=target;counts['raster_'+str(raster)]+=1
  row={'frame':frames,'raster':raster,'state':state,'events':events};rows.append(row)
  if frames%100==0:print('progress',frames,dict(counts),flush=True)
  assert raster==262 or (frames==1 and raster==35),row
 (out/'rows.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in rows));(out/'summary.json').write_text(json.dumps({'frames':frames,'counts':counts},indent=2));print('SUMMARY',frames,dict(counts))
