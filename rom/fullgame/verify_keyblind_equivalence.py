"""Exact controller replay equivalence at public observations; no POKE.
The candidate has the same gameplay rules but shorter collision routines.
This test does not imply equivalence for all input sequences.
"""
import argparse,hashlib,json
from pathlib import Path
from time import monotonic
from capture import Session,BIN,record
from replay import peek
from aperture_audit import TV
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('trace',type=Path);a=p.parse_args();rom=a.rom.resolve();rows=[json.loads(l) for l in a.trace.open() if l.startswith('{')];expected=[r for r in rows if r.get('event')=='observation'];cmds=[bytes.fromhex(r['hex']).decode().rstrip('\x04') for r in rows if r.get('event')=='tx'];record('identity',rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),trace_sha256=hashlib.sha256(a.trace.read_bytes()).hexdigest());assert not any(c.startswith('POKE') for c in cmds)
with Session([str(BIN),'HEADLESS',str(rom)],'equivalence-replay',session_limit=360) as s:
 s.receive(monotonic()+30);index=0;bad=[];hist={}
 for c in cmds:
  if c.startswith('STICK LEFT '):s.command(c);continue
  if c!='STEP FRAME':continue
  s.command(c);old=expected[index];index+=1
  mode,life,room,done=peek(s,[0xa9,0xac,0xba,0xb3]);pos=peek(s,[0x80,0x81]);nx,ny,alive=(peek(s,range(b,b+5)) for b in (0x91,0x96,0xa0));key=peek(s,[0xaf])[0]&127;keypos=peek(s,[0xb0,0xb1]) if key==1 else None;shot,hunt=peek(s,[0x84,0x88]);total=int(TV.fullmatch(s.command('TV FRAME').decode())[3]);hist[total]=hist.get(total,0)+1
  actual={'mode':mode,'lives':life,'room':room,'done':done,'player':pos,'npcs':[list(q) for q in zip(nx,ny,alive)],'key':key,'keypos':keypos,'shot':shot,'hunt':hunt,'scanlines':total};diff={k:[old[k],v] for k,v in actual.items() if old[k]!=v}
  if diff:bad.append(index);record('observation_diff',frame=index,diff=diff)
  if len(bad)>=10:break
 scorelo,scorehi,lives=peek(s,[0xaa,0xab,0xac]);record('equivalence_summary',frames=index,expected=len(expected),mismatch=bad,scanlines=hist,score=scorelo+scorehi*256,lives=lives)
 assert index==len(expected) and not bad
