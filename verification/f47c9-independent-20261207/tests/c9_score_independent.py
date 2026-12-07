#!/usr/bin/env python3
"""Independent F47 C9 score/gate/HUD oracle. Synthetic starting state, actual events.
    Authoritative arithmetic is supplied by MAIN user order, not developer test oracles.
    Immutable ROM and stock emulator qualified by exact SHA. No production modification.
"""
import sys,re,json,time,hashlib,collections
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'src/fullgame'))
import capture
capture.record=lambda *args,**kwargs:None
from capture import Session
ROM=R/'rom/let-me-out.bin';G=R/'qualify/gopher-stock'
assert hashlib.sha256(ROM.read_bytes()).hexdigest()=='e9cfc8f6951a71997d87efdeefa4156044d6494c53d53105ca3c0f20b14899c2'
assert hashlib.sha256(G.read_bytes()).hexdigest()=='801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da'
from map_bank import load_maps
from build import ROOT,HERE
from prove_progression import walkable
from aperture_audit import native_picture,TV
MAPS=list(load_maps(ROOT,HERE).values())
def peek(s,adrs):
 return [int(re.search(rb'= 0x([0-9a-f]+)',s.command('PEEK 0x%04x'%x))[1],16) for x in adrs]
def poke(s,d):
 for addr,v in d.items():s.command(f'POKE 0x{addr:04x} 0x{v&255:02x}')
def number_bcd(v):
 if v>65535:raise ValueError(v)
 return [(v//(10**(2*i+1))%10)*16+v//(10**(2*i))%10 for i in range(2)]+[v//10000]
def decimal(q):
 assert len(q)==3 and all((v>>4)<=9 and (v&15)<=9 for v in q),(q,'invalid packed decimal')
 return sum(((x>>4)*10+(x&15)) * (100**i) for i,x in enumerate(q))
def state(s):
 q=peek(s,[0xaa,0xab,0xe0,0xe1,0xe2,0xe3,0xac,0xc8,0xcf,0xd6,0xaf,0xb3,*range(0xa0,0xa5),0xa9,0xf7,0x80,0x81,0xae])
 return {'S':q[0]+256*q[1],'baseBCD':decimal(q[2:5]),'preview':q[16], 'G':q[5], 'lives':q[6], 'best':decimal(q[7:10]), 'key':q[10], 'roomdone':q[11], 'life':q[12:16], 'tier':q[17], 'f7':q[18], 'player':[q[19],q[20]],'carrier':q[21]}
def anticipated(st):
 d=sum(0<=v<128 for v in st['life']);k=int(st['key']==2)
 return min(65535,st['S']+max(0,120*k-60*d))
def guard(q,label):
 assert q['S']<=65535 and q['G']<=131 and q['best']>=q['S'],(label,q)
 if q['roomdone']==0 and q['lives']>0 and q['tier']<128:
  assert q['baseBCD']+((q['preview']>>4)*10+(q['preview']&15))==anticipated(q),(label,'incorrect preview',q,anticipated(q))
  assert q['G']<=q['S']//500,(label,'gate exceeding score',q)
 else:
  assert q['preview']==0 or q['roomdone']==1,(label,'preview during transition',q)
 return True
TOTAL=collections.Counter();RESULT=[];SNAPSHOT_CASES=[]
def log_case(case,checks):RESULT.append({'case':case,'checks':checks});TOTAL['cases']+=1
with Session([str(G),'HEADLESS',str(ROM)],'independent-c9-score-hud',session_limit=1900) as s:
 s.receive(time.monotonic()+35)
 assert 'v0.57.2' in s.command('VERSION REVISION').decode();assert s.command('CARTRIDGE MAPPER').decode().strip()=='F6'
 def buttons(bs=()):
  for b in ['LEFT','RIGHT','UP','DOWN','FIRE']:s.command('STICK LEFT NO'+b)
  for b in bs:s.command('STICK LEFT '+b)
  v=peek(s,[0x280,0x0c]);exp=255-sum({'LEFT':64,'RIGHT':128,'UP':16,'DOWN':32}.get(x,0) for x in bs)
  assert v[0]==exp and bool(v[1]&128)==('FIRE' not in bs),(bs,v,exp)
 def step(label,bs=(), check=True):
  buttons(bs);before=state(s);s.command('STEP FRAME');msg=s.command('TV FRAME').decode();m=re.search(r'total: (\d+)',msg);assert m,msg
  scan=int(m[1]);assert scan==262,(label,scan)
  q=state(s);TOTAL['frames']+=1
  if check:guard(q,label)
  return before,q
 for _ in range(24):s.command('STEP FRAME')
 buttons(['FIRE']);s.command('STEP FRAME');buttons();s.command('STEP FRAME')
 cold=state(s);assert cold['S']==0 and cold['G']==0 and cold['lives']==3 and cold['f7']&128,(cold,'cold init preview')
 TOTAL['natural_cold_start']+=1
 def door_fixture(room,score,dead,lives=3,best=None,gate=None):
  # Actual legal score S reaches only multiples of 60 or 65535; synthetic near-threshold
  # neighborhoods are explicitly separate, never counted natural reachability.
  d={0xa9:0,0xba:room,0x80:72,0x81:82,0x84:0,0x88:0,0x83:0,0xaf:1,0xb2:0,0xb3:0,0xac:lives,0xae:0,0xaa:score&255,0xab:score>>8,0xe3:score//500 if gate is None else gate,0xa4:0,0xf7:(number_bcd(min(60,65535-score))[0] if dead==1 else 0),0xa6:0,0xb0:72,0xb1:82}
  for i in range(4):d.update({0xa0+i:0 if i<dead else 255,0x9b+i:0,0x91+i:20+27*i,0x96+i:30+25*i})
  for add,v in zip([0xe0,0xe1,0xe2],number_bcd(score)):d[add]=v
  for add,v in zip([0xc8,0xcf,0xd6],number_bcd(score if best is None else best)):d[add]=v
  poke(s,d)
 def pickup():
  before,after=step('actual-pickup');assert after['key']==2,(before,after)
  assert after['S']==before['S'] and after['G']==before['G'] and after['lives']==before['lives'],(before,after)
  return after
 def finish(room):
  # The player must traverse the actual top/bottom exit aperture by joystick.
  poke(s,{0x80:74,0x81:167 if room%2 else 1,0xb2:1,0xa6:0,0x84:0,0x88:0})
  before,after=step('actual-physical-door-cross',('DOWN',) if room%2 else ('UP',),check=False)
  assert after['roomdone']==1,(room,before,after)
  return before,after
 scores=[0,420,480,540,960,1020,1500,65460,65520,65535]
 for room in range(4):
  for score in scores:
   for dead in range(1,5):
    door_fixture(room,score,dead);after=pickup();expectP=min(65535,score+max(0,120-60*dead))
    assert after['baseBCD']+((after['preview']>>4)*10+(after['preview']&15))==expectP,(room,score,dead,'pickup',after)
    before,rep=step('repeat-key-not-retrigger');assert rep['preview']==after['preview'] and rep['S']==score,(room,score,dead,after,rep)
    _,exit_=finish(room);expected=min(65535,score+60*(4-dead));delta=expected//500-score//500
    assert (exit_['S'],exit_['baseBCD'],exit_['G'],exit_['lives'],exit_['best'])==(expected,expected,expected//500,3+delta,expected),(room,score,dead,expected,exit_)
    TOTAL['door_exits']+=1;TOTAL['pickup_events']+=1;TOTAL['repeat_ignored']+=1
    if delta:TOTAL['bonus_awards']+=delta
    log_case(f'room{room}-S{score}-kills{dead}',{'visible':expectP,'committed':expected,'bonus':delta,'raster':262})
    if score in (480,65460,65520,65535) and dead in (1,4):SNAPSHOT_CASES.append((room,score,dead,expected))
  print('C9_ROOM',room,'PASS',len(scores)*4,'exits',flush=True)
 # Actual kill transition: one live target in each map, a bullet via RAM origin, actual hit.
 for room,grid in enumerate(MAPS):
  pos=next((x,y) for y in range(26,146) for x in range(22,140) if walkable(grid,(x,y)) and grid[y//8][(x-1)//4]=='.' and walkable(grid,(x+1,y)))
  x,y=pos;door_fixture(room,480,0);poke(s,{0xaf:0,0x80:12,0x81:82,0x91:x,0x96:y,0xa0:255,0x84:1,0x85:x-1,0x86:y,0x87:8,0xa6:0,0x88:0,0xf7:0xe0})
  before,after=step('first-natural-hit');assert after['life'][0]==24,(room,after,x,y)
  assert (after['f7']&128)==0 and after['preview']==0 and after['S']==480,(room,'first kill accounting',after)
  # second actor hit genuinely removes pending preview if any, without key pickup.
  poke(s,{0xaf:2,0xa4:0x60,0xa0:0,0xa1:255,0x91+1:x,0x96+1:y,0x84:1,0x85:x-1,0x86:y,0x87:8,0xf7:0x60,0x88:0,0xa6:0})
  before,two=step('second-real-hit');assert two['life'][1]==24 and two['f7']==0 and two['preview']==0,(room,two)
  TOTAL['accepted_shot_kills']+=2
 # Rollback on terminal death, BEFORE score is committed, with actual overlap.
 for room in range(4):
  door_fixture(room,480,1,lives=2);p=pickup();assert p['preview']==0x60 and p['baseBCD']==480
  poke(s,{0x80:32,0x81:82,0x91+1:32,0x96+1:82,0xa1:255,0x88:1,0x84:0,0xa6:0})
  before,dead=step('actual-player-contact',check=False)
  assert dead['S']==480 and dead['baseBCD']==480 and dead['preview']==0 and dead['lives']==1 and dead['roomdone']>=3,(room,'rollback',before,dead)
  assert dead['best']==480 and dead['G']==0,(room,'best leaked from provisional points',dead)
  TOTAL['rollback']+=1
 # High life presentation: internal 100, HUD modulo 100 (known limitation).
 door_fixture(0,65460,1,lives=99);pickup();_,end=finish(0)
 assert end['lives']==100 and end['G']==131 and end['S']==65535,(end,'high life internal')
 TOTAL['life_over_99']+=1
 # New game: reset gate S lives, preserve best committed; inspect actual console reset.
 buttons([]);s.command('PANEL HOLD RESET');s.command('STEP FRAME');s.command('PANEL RELEASE RESET')
 q=state(s);assert q['S']==0 and q['G']==0 and q['lives']==3,(q,'new game reset')
 TOTAL['console_reset']+=1
res={'rom_sha256':hashlib.sha256(ROM.read_bytes()).hexdigest(),'stock_sha256':hashlib.sha256(G.read_bytes()).hexdigest(),'status':'PASS','coverage':dict(TOTAL),'sampled_reachable_score_lattice':scores,'test_cases':RESULT,'screenshots_pending':SNAPSHOT_CASES}
(R/'results/c9-score-independent.json').write_text(json.dumps(res,indent=2));print('FINAL',json.dumps({'coverage':dict(TOTAL),'cases':len(RESULT),'status':'PASS'}))
