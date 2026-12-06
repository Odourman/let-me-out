#!/usr/bin/env python3
"""Read-only actual TIA alarm/music register sequence following real Fire input and Reset.
No sound function injection. Synthetic enemy arrangement declared in event log.
"""
import sys,time,re,json,hashlib,collections
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'src/tree/rom/fullgame'))
import capture
capture.record=lambda *a,**k:None
from capture import Session
ROM=(Path(__file__).resolve().parents[1]/'rom/let-me-out.bin');G=R/'evidence/qualify/gopher-stock'
def peek(s,adrs):return [int(re.search(rb'= 0x([0-9a-f]+)',s.command('PEEK 0x%04x'%x))[1],16) for x in adrs]
def audio(s):
 val=s.command('AUDIO').decode().strip();m=re.fullmatch(r'ch0: ([01]{4}) @ ([01]{5}) \^ ([01]{4})\s+ch1: ([01]{4}) @ ([01]{5}) \^ ([01]{4})',val);assert m,val
 return [list(map(lambda x:int(x,2),m.groups()[:3])),list(map(lambda x:int(x,2),m.groups()[3:]))]
def frame(s):
 s.command('STEP FRAME');r=int(s.command('TV FRAME').decode().split('total: ')[-1]);assert r==262,r
 defstate=peek(s,[0x88,0xf6,0xdf,0xb3,0xba,0xac]);return audio(s),defstate
results=[]
with Session([str(G),'HEADLESS',str(ROM)],'independent-TIA-alarm',session_limit=250) as s:
 s.receive(time.monotonic()+15)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');frame(s);s.command('STICK LEFT NOFIRE')
 r,st=frame(s);print('baseline',r,st)
 # Genuine shooting and hunt activation with original room actors; release after first shot.
 s.command('STICK LEFT UP');s.command('STICK LEFT FIRE');r,st=frame(s);print('first-shot',r,st)
 s.command('STICK LEFT NOFIRE');s.command('STICK LEFT NOUP')
 for i in range(96):
  r,st=frame(s);results.append({'frame':i+1,'audio':r,'state':st})
  if i%16==0:print('after shot',i+1,r,st)
 # Physical console reset must cancel alarm and restore normal musical channel.
 s.command('PANEL HOLD RESET');r,st=frame(s);results.append({'frame':'reset-held','audio':r,'state':st})
 s.command('PANEL RELEASE RESET');r,st=frame(s);results.append({'frame':'reset-release','audio':r,'state':st});print('after-reset',r,st)
 for i in range(16):r,st=frame(s);results.append({'frame':'post-'+str(i),'audio':r,'state':st})
counts=collections.Counter(tuple(x['audio'][1]) for x in results)
summary={'rom_sha256':hashlib.sha256(ROM.read_bytes()).hexdigest(),'audio1_channel_variants':{str(k):v for k,v in counts.items()},'samples':len(results),'rows':results}
(R/'results/alarm.json').write_text(json.dumps(summary,indent=2));print('SUMMARY',summary['audio1_channel_variants'])
