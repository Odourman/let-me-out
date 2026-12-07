#!/usr/bin/env python3
"""Independent F4.6.6-D timing witness execution (synthetic entry condition).
Uses an untouched SHA-qualified stock Gopher v0.57.2, no game source edits.
Each fixture uses actual decoded RAM and numeric physical controller pins.
A completed raster, no timer underflow, deadline and stage distinctions required.
Archive supplied states are stimuli only, not an outcome oracle.
"""
import os,sys,json,re,hashlib,time,argparse,traceback
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];SRC=ROOT/'rom/fullgame';sys.path.insert(0,str(SRC))
import capture
capture.record=lambda *a,**k:None
from capture import Session
ROM=Path(os.environ['F47_ROM']);G=Path('/workspace/.g5ar-env01/bin/gopher2600')
V=ROM.with_name('video.sym');L=ROM.with_name('map-service.sym')
assert hashlib.sha256(ROM.read_bytes()).hexdigest()=='e9cfc8f6951a71997d87efdeefa4156044d6494c53d53105ca3c0f20b14899c2'
assert hashlib.sha256(G.read_bytes()).hexdigest()=='801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da'
def symbols(path):
 return {parts[0]:parts[1] for l in path.read_text().splitlines() if (parts:=l.split()) and len(parts)>1 and re.fullmatch('[0-9a-f]{4}',parts[1])}
VS=symbols(V);LS=symbols(L)
ROM_BYTES=ROM.read_bytes();BUTTONS={'LEFT':64,'RIGHT':128,'UP':16,'DOWN':32}
def state(s):
 lines=s.command('RAM').decode().splitlines();data=[]
 for l in lines:
  if re.match(r'^000000[0-7]0 ',l):data.extend(int(x,16) for x in l.split('|')[0].split()[1:])
 assert len(data)==128,(len(data),lines[:3]);return data[:120]
def peek(s,addrs):
 v=[]
 for addr in addrs:
  msg=s.command('PEEK 0x%04x'%addr);m=re.search(rb'= 0x([0-9a-f]+)',msg);assert m,(addr,msg);v.append(int(m[1],16))
 return v
def tv(s):
 msg=s.command('TV').decode();m=re.fullmatch(r'FR=(\d+) SL=(\d+) CL=(-?\d+)',msg.strip());assert m,msg
 fr,sl,cl=map(int,m.groups());return {'frame':fr,'sl':sl,'cl':cl,'beam':228*sl+cl}
def stop(s,label,table,banks,minsl=0):
 pc=int(table[label],16);s.command('CLEAR BREAKS');s.command('BREAK PC 0x%04x'%pc)
 for i in range(70):
  s.command('RUN');t=tv(s);bankoff=pc&4095
  bytes_actual=bytes(peek(s,[pc+j for j in range(5)]))
  if t['sl']>=minsl and any(bytes_actual==ROM_BYTES[k*4096+bankoff:k*4096+bankoff+5] for k in banks):
   s.command('CLEAR BREAKS');return t
 raise RuntimeError(f'unreachable breakpoint {label}, last={t}, PC {pc:04x}')
def pads(s,buttons):
 for b in ['LEFT','RIGHT','UP','DOWN','FIRE']:s.command('STICK LEFT NO'+b)
 for b in buttons:s.command('STICK LEFT '+b)
 pins=peek(s,[0x280,0x0c,0x282]);want=255-sum(BUTTONS.get(b,0) for b in buttons)
 assert pins[0]==want and bool(pins[1]&128)==('FIRE' not in buttons),(pins,buttons,want)
 return pins
def inject(s,a):
 assert len(a)==120
 for i in range(0,120,24):
  s.command('POKE 0x%04x '%(128+i)+' '.join('0x%02x'%x for x in a[i:i+24]))
 assert state(s)==a,'RAM write readback mismatch'
def measure(s,stage,tvstate):
 timer=s.command('RIOT TIMER').decode().strip()
 m=re.search(r'INTIM=0x([\da-f]+) remn=0x([\da-f]+).*TIMINT=(\w+)',timer,re.I);assert m,timer
 v,r=int(m[1],16),int(m[2],16);under=bool(m[3].lower()=='true');
 left=(258*228-68-tvstate['beam'])/3
 return {'stage':stage,'scanline':tvstate['sl'],'clock':tvstate['cl'],'remaining_to_258':left,'intim':v,'timer_remainder':r,'underflowed':under,'to_timer_underflow':None if under else v*64+r,'to_timer_zero':None if under else max(0,(v-1)*64+r)}
def run(cases,out):
 result=[]
 with Session([str(G),'HEADLESS',str(ROM)],'independent-f466-final-witnesses',session_limit=1800) as s:
  s.receive(time.monotonic()+35)
  assert 'v0.57.2' in s.command('VERSION REVISION').decode()
  assert s.command('CARTRIDGE MAPPER').decode().strip()=='F6'
  for _ in range(24):s.command('STEP FRAME')
  s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE')
  for k,c in enumerate(cases):
   test={'id':c['id'],'classification':c.get('classification','unclassified'),'source':c.get('source'),'input_states':[],'observed':[]}
   try:
    stop(s,'Frame',VS,[0,3]);initial=list(c['initial']);S=initial[42]+256*initial[43];D=sum(x<128 for x in initial[32:36]);initial[119]=(int(f'{min(60,65535-S):02}',16)|(128 if D==0 else 0)) if D<=1 else 0;inject(s,initial)
    controls=c.get('inputs') or [c['buttons']] if 'buttons' in c else c.get('inputs')
    assert controls
    for step,buttons in enumerate(controls):
     pins=pads(s,buttons);before=state(s)
     wait=measure(s,'WaitBlank',stop(s,'WaitBlank',VS,[0,3])) if step==0 else None
     gameplay=measure(s,'Gameplay',stop(s,'Gameplay',LS,[2],230))
     gamecache=state(s)[31];live_pins=peek(s,[0x280,0x0c,0x282]);assert live_pins[:2]==pins[:2],(pins,live_pins)
     over=measure(s,'Overscan',stop(s,'Overscan',VS,[0,3],230))
     tail=measure(s,'FrameTail',stop(s,'Frame',VS,[0,3],230))
     s.command('STEP FRAME')
     scan=int(s.command('TV FRAME').decode().split('total: ')[-1]);after=state(s)
     test['observed'].append({'step':step,'buttons':buttons,'pins':pins,'before':before,'after':after,'wait':wait,'game':gameplay,'gamecache':gamecache,'over':over,'tail':tail,'scanlines':scan})
     if scan!=262 or over['underflowed'] or over['remaining_to_258']<=0 or tail['remaining_to_258']<=0:
      test['status']='REAL_TIMING_FAILURE';break
     if after[51]>=3:break
    test.setdefault('status','PASS')
   except Exception as e:
    test['status']='HARNESS_OR_EXECUTION_ERROR';test['exception']=repr(e);test['traceback']=traceback.format_exc()[-1200:]
   result.append(test)
   print(k+1,len(cases),test['id'],test['status'],[(round(x['over']['remaining_to_258'],2),x['tail']['remaining_to_258'],x['scanlines']) for x in test['observed']],flush=True)
   if test['status']=='HARNESS_OR_EXECUTION_ERROR':break
 out.write_text(json.dumps({'rom_sha256':hashlib.sha256(ROM.read_bytes()).hexdigest(),'stock_gopher_sha256':hashlib.sha256(G.read_bytes()).hexdigest(),'results':result},indent=2))
 return result
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--mode',choices=['directed','review','181','extra','stages'],default='directed');ap.add_argument('--out',required=True);a=ap.parse_args()
 rdir=ROOT/'evidence/LET-ME-OUT-F466-D-FINAL-READBACK/rerun'
 if a.mode=='181':
  c=json.loads((ROOT/'tests/f47/overscan181.json').read_text());c['inputs']=[['DOWN','RIGHT']];cases=[c]
 elif a.mode=='stages':
  cases=json.loads((ROOT/'tests/f47/cache_stage_cases.json').read_text())
 elif a.mode=='extra':
  cases=json.loads((ROOT/'tests/f47/extra_timing_cases.json').read_text())
 elif a.mode=='directed':
  inp=json.loads((rdir/'corpus-directed.json').read_text());cases=[c for c in inp if re.fullmatch(r'W00[1-9]|W01[0-3]|hot-(129|8976|13459|18269)',c['id'])]
 else:
  inp=json.loads((rdir/'corpus-review.json').read_text());cases=[c for c in inp if c['id'] in ['R466-17-3','P7-near-399']]
 results=run(cases,Path(a.out));assert len(results)==len(cases) and all(x['status']=='PASS' for x in results),results;print(json.dumps({'cases':len(results),'pass':sum(x['status']=='PASS' for x in results),'fail':sum(x['status']=='REAL_TIMING_FAILURE' for x in results),'errors':sum(x['status']=='HARNESS_OR_EXECUTION_ERROR' for x in results)}))
