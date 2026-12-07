"""Controller-only exact score and repurposed RIOT byte oracle; no RAM writes."""
import sys,json,time,random,hashlib,collections
from pathlib import Path
import capture
from capture import Session,BIN
from replay import peek
capture.record=lambda *a,**k:None
rom=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True);seed=int(sys.argv[3]);profile=sys.argv[4];n=int(sys.argv[5]);label=sys.argv[6];sha=hashlib.sha256(rom.read_bytes()).hexdigest()
assert sha=={'B':'e9cfc8f6951a71997d87efdeefa4156044d6494c53d53105ca3c0f20b14899c2','D':'c0e7e27c2ed8aacceac49d2e88a695027afb6ee0483f5e64ea76f31cfdf6a3b9'}[label]
rng=random.Random(seed);hist=collections.Counter();events=collections.Counter();active=0;bad=[];old=set();prior=None;choices=[(),('LEFT',),('RIGHT',),('UP',),('DOWN',),('LEFT','UP'),('RIGHT','UP'),('LEFT','DOWN'),('RIGHT','DOWN')]
def val(b):return sum(((x>>4)*10+(x&15))*100**i for i,x in enumerate(b))
with Session([str(BIN),'HEADLESS',str(rom)],f'F47-{label}-{seed}-{profile}',session_limit=1800) as s, (out/'inputs.jsonl').open('w') as f,(out/'state.jsonl').open('w') as st:
 s.receive(time.monotonic()+15);assert 'v0.57.2' in s.command('VERSION REVISION').decode();assert s.command('CARTRIDGE MAPPER').decode().strip()=='F6'
 for i in range(n):
  buttons=set(old)
  if i%9==0:
   buttons=set(rng.choice(choices if profile!='diagonal' else choices[5:]))
   if rng.random()<(.8 if profile=='fire' else .5 if profile=='diagonal' else .35):buttons.add('FIRE')
  elif i%9==2 and profile!='fire':buttons.discard('FIRE')
  if i%1800==1799:buttons.add('RESET')
  else:buttons.discard('RESET')
  if buttons!=old:
   if ('RESET' in old)!=('RESET' in buttons):s.command('PANEL HOLD RESET' if 'RESET' in buttons else 'PANEL RELEASE RESET')
   for b in ('LEFT','RIGHT','UP','DOWN','FIRE'):s.command('STICK LEFT NO'+b)
   for b in sorted(buttons-{'RESET'}):s.command('STICK LEFT '+b)
  pins=peek(s,[0x280,0x0c,0x282]);exp=255-sum({'LEFT':64,'RIGHT':128,'UP':16,'DOWN':32}.get(b,0) for b in buttons)
  assert pins[0]==exp and bool(pins[1]&128)==('FIRE' not in buttons) and bool(pins[2]&1)==('RESET' not in buttons),(i,buttons,pins)
  old=buttons.copy();s.command('STEP FRAME');r=int(s.command('TV FRAME').decode().split('total: ')[1]);hist[r]+=1
  q=peek(s,[0x80,0x81,0x84,0x85,0x86,0x87,0xac,0xba,0xb3,0xae,0xa6,0xa4,0xa9,0xaa,0xab,0xe0,0xe1,0xe2,0xe3,0xaf,0xa0,0xa1,0xa2,0xa3,0xc8,0xcf,0xd6,0xf7]);S=q[13]+256*q[14];P=val(q[15:18])+(val([q[11]]) if label=='B' else 0);G=q[18];K=q[19];D=sum(x<128 for x in q[20:24]);best=val(q[24:27]);act=q[12]<128 and q[6]>0 and q[8]==0 and r==262;active+=int(act)
  if prior:
   if P>prior[0]:events['increase']+=1
   if P<prior[0]:events['decrease']+=1
   if G>prior[1]:events['bonus']+=G-prior[1]
   if q[2] and not prior[2]:events['launch']+=1
  prior=(P,G,q[2]);f.write(json.dumps(dict(index=i+1,buttons=sorted(buttons)))+'\n');st.write(json.dumps(dict(index=i+1,raster=r,state=q,pins=pins,S=S,P=P,G=G,best=best))+'\n')
  if i>22:
   assert q[9]<4 and q[10]<=4,(i,q)
   if label=='B':
    expP=min(65535,S+max(0,120*int(K==2)-60*D)) if act else S
    if q[12]<128:assert P==expP and G==S//500 and best>=S,(i,q,expP,P,S,G,best)
    expected_backup=int(f'{min(60,65535-S):02d}',16) if act and K==2 and D==1 else 0
    if q[12]<128:assert q[11]==expected_backup,(i,q,expected_backup)
    if act:
     potential=(int(f'{min(60,65535-S):02}',16)|(128 if D==0 else 0)) if D<=1 else 0
     assert q[27]==potential,(i,q,potential)
   else:assert q[11]==0,(i,q)
  if r!=262 and not(i==0 and r==35):bad.append([i+1,r,q,pins]);break
summary=dict(sha=sha,seed=seed,profile=profile,frames=i+1,intended=n,hist=dict(hist),active=active,events=dict(events),bad=bad,pin_qualified=i+1,input_sha=hashlib.sha256((out/'inputs.jsonl').read_bytes()).hexdigest());(out/'summary.json').write_text(json.dumps(summary,indent=2));print(summary,flush=True);assert not bad and i+1==n
