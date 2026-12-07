#!/usr/bin/env python3
"""Independent actual TIA audio-register observations on frozen D.
Uses stock Gopher v0.57.2, actual game-triggered shot/pickup/contact/restart.
Synthetic setup is explicitly disclosed; no PC/A injection and no sound routine call.
"""
import sys,json,time,re,hashlib,traceback
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'src/fullgame'))
import capture
capture.record=lambda *a,**k:None
from capture import Session
ROM=(Path(__file__).resolve().parents[1]/'rom/let-me-out.bin');G=R/'qualify/gopher-stock'
assert hashlib.sha256(ROM.read_bytes()).hexdigest()=='e9cfc8f6951a71997d87efdeefa4156044d6494c53d53105ca3c0f20b14899c2'
def peek(s,adrs):
 return [int(re.search(rb'= 0x([0-9a-f]+)',s.command('PEEK 0x%04x'%x))[1],16) for x in adrs]
def poke(s,d):
 for x,val in d.items():s.command(f'POKE 0x{x:04x} 0x{val&255:02x}')
def audio(s):
 val=s.command('AUDIO').decode().strip();mat=re.fullmatch(r'ch0: ([01]{4}) @ ([01]{5}) \^ ([01]{4})\s+ch1: ([01]{4}) @ ([01]{5}) \^ ([01]{4})',val);assert mat,val
 return [list(map(lambda x:int(x,2),mat.groups()[:3])),list(map(lambda x:int(x,2),mat.groups()[3:]))]
def step(s,label,log):
 s.command('STEP FRAME');tv=s.command('TV FRAME').decode();r=int(tv.split('total: ')[-1]);assert r==262,(label,tv)
 regs=audio(s);st=peek(s,[0x80,0x81,0x83,0x84,0x88,0x9f,0xa0,0xac,0xaf,0xb0,0xb1,0xb2,0xb3,0xba,0xdf,0xf6,0xf7]);row={'label':label,'audio':regs,'state':st,'raster':r};log.append(row);print(label,regs,'ticks',st[14],'lives',st[7],'key',st[8],'roomDone',st[12],flush=True);return row
def input_(s,buttons):
 for b in ('LEFT','RIGHT','UP','DOWN','FIRE'):s.command('STICK LEFT NO'+b)
 for b in buttons:s.command('STICK LEFT '+b)
 return peek(s,[0x280,0x0c])
def fixture(s,room):
 input_(s,[])
 poke(s,{0xa9:0,0xba:room,0x80:12,0x81:82,0x84:0,0x88:0,0x83:0,0xaf:0,0xb2:0,0xb3:0,0xac:3,0xa0:0,0xa1:0,0xa2:0,0xa3:0,0xa4:0,0xaa:0,0xab:0,0xdf:0,0xf7:0,0xe0:0,0xe1:0,0xe2:0,0xe3:0})
records=[];bugs=[]
with Session([str(G),'HEADLESS',str(ROM)],'independent-TIA-audio',session_limit=720) as s:
 s.receive(time.monotonic()+35)
 for _ in range(24):s.command('STEP FRAME')
 input_(s,['FIRE']);s.command('STEP FRAME');input_(s,[]);step(s,'cold-start',records)
 for room in range(4):
  fixture(s,room);step(s,f'room{room}-music-idle',records)
  input_(s,['UP','FIRE']);shoot=step(s,f'room{room}-actual-fire',records)
  assert shoot['audio'][0][2]>0,shoot
  input_(s,[]);step(s,f'room{room}-release',records)
  fixture(s,room)
  poke(s,{0xaf:1,0xb0:12,0xb1:82})
  got=step(s,f'room{room}-actual-key-pickup',records)
  keys=peek(s,[0xaf,0xb2,0xdf]);assert keys[0]==2,keys
  input_(s,['UP','FIRE']);shot=step(s,f'room{room}-shot-under-key-cue',records)
  # The accepted acoustic priority rule: pickup cue remains dominant over shot start.
  if shot['audio'][0]!=got['audio'][0]:bugs.append((room,'pickup preemption?',got['audio'],shot['audio']))
  input_(s,[])
  fixture(s,room)
  poke(s,{0x88:1,0x91:12,0x96:82,0xa0:255,0xa6:1,0xac:3})
  death=step(s,f'room{room}-actual-player-contact',records)
  assert peek(s,[0xac,0xb3])==[2,26],(room,'death state')
  assert death['audio'][0][2]>=got['audio'][0][2],(room,'death volume',death,got)
  for i in range(26):
   rr=step(s,f'room{room}-death-animation-{i+1}',records)
  # forced game-over condition only (not inherited false claim of natural history)
  fixture(s,room)
  poke(s,{0xac:0,0xb3:2,0xdf:0})
  s.command('STICK LEFT NOFIRE')
  step(s,f'room{room}-gameover-ready',records)
  input_(s,['FIRE']);step(s,f'room{room}-restart-fire',records)
  assert peek(s,[0xac,0xb3])==[3,0],(room,'restart state')
  input_(s,[])
summary={'rom_sha256':hashlib.sha256(ROM.read_bytes()).hexdigest(),'observer':'Gopher0.57.2 stock AUDIO register decoder','real_game_events':4*4,'observed_frames':len(records),'priority_differences':bugs,'rows':records}
(R/'results/c9-audio.json').write_text(json.dumps(summary,indent=2));print('AUDIO_SUMMARY',len(records),'priority_diffs',bugs)
