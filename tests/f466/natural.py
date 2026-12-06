"""Controller-only stress. Numeric pin qualification every completed frame.
No RAM writes, no artificial start states; candidate and D can use identical inputs."""
import sys,json,time,random,hashlib,collections
from pathlib import Path
import capture
from capture import Session,BIN
from replay import peek
capture.record=lambda *a,**k:None
rom=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
seed=int(sys.argv[3]);profile=sys.argv[4];n=int(sys.argv[5]);label=sys.argv[6]
expected={'B':'c0e7e27c2ed8aacceac49d2e88a695027afb6ee0483f5e64ea76f31cfdf6a3b9','D':'c8beb031182593b6fcf0d5a88f6f7b441212e92050e4f4c49531f35fa8fb2354'}[label];actual=hashlib.sha256(rom.read_bytes()).hexdigest();assert expected==actual
rng=random.Random(seed);hist=collections.Counter();flights=collections.Counter();active=launches=resets=0;bad=[];old=set();prior=None
choices=[(),('LEFT',),('RIGHT',),('UP',),('DOWN',),('LEFT','UP'),('RIGHT','UP'),('LEFT','DOWN'),('RIGHT','DOWN')]
with Session([str(BIN),'HEADLESS',str(rom)],f'F465-{label}-{seed}-{profile}',session_limit=1200) as s, (out/'inputs.jsonl').open('w') as f,(out/'state.jsonl').open('w') as st:
 s.receive(time.monotonic()+15);assert 'v0.57.2' in s.command('VERSION REVISION').decode();assert s.command('CARTRIDGE MAPPER').decode().strip()=='F6'
 for i in range(n):
  buttons=set(old)
  if i%9==0:
   buttons=set(rng.choice(choices if profile!='diagonal' else choices[5:]))
   if rng.random()<(.8 if profile=='fire' else .5 if profile=='diagonal' else .35):buttons.add('FIRE')
  elif i%9==2 and profile!='fire':buttons.discard('FIRE')
  if i%1800==1799:buttons.add('RESET');resets+=1
  else:buttons.discard('RESET')
  if buttons!=old:
   if ('RESET' in old)!=('RESET' in buttons):s.command('PANEL HOLD RESET' if 'RESET' in buttons else 'PANEL RELEASE RESET')
   for b in ('LEFT','RIGHT','UP','DOWN','FIRE'):s.command('STICK LEFT NO'+b)
   for b in sorted(buttons-{'RESET'}):s.command('STICK LEFT '+b)
  pins=peek(s,[0x280,0x0c,0x282]);exp=255-sum({'LEFT':64,'RIGHT':128,'UP':16,'DOWN':32}.get(b,0) for b in buttons)
  assert pins[0]==exp and bool(pins[1]&128)==('FIRE' not in buttons) and bool(pins[2]&1)==('RESET' not in buttons),(i,buttons,pins)
  old=buttons.copy();s.command('STEP FRAME');r=int(s.command('TV FRAME').decode().split('total: ')[1]);hist[r]+=1
  q=peek(s,[0x80,0x81,0x84,0x85,0x86,0x87,0xac,0xba,0xb3,0xae,0xa6,0xa4,0xa9]);active+=int(q[12]<128 and q[6]>0 and q[8]==0 and r==262)
  launches+=int(q[2]!=0 and (prior is None or prior[2]==0))
  if prior and prior[2] and q[2] and prior[5]==q[5] and prior[7]==q[7] and 'RESET' not in buttons and prior[8]==q[8]==0:
   d=max(abs(q[3]-prior[3]),abs(q[4]-prior[4]));flights[d]+=1
  prior=q
  f.write(json.dumps(dict(index=i+1,buttons=sorted(buttons)))+'\n');st.write(json.dumps(dict(index=i+1,raster=r,state=q,pins=pins))+'\n')
  if (r!=262 and not(i==0 and r==35)) or (i>22 and (q[9]>=4 or q[10]>4 or q[11]!=0)):
   bad.append([i+1,r,q,pins]);break
summary=dict(sha=actual,seed=seed,profile=profile,frames=i+1,intended=n,hist=dict(hist),active=active,launches=launches,resets=resets,continuing_shot_displacement=dict(flights),bad=bad,pin_qualified=i+1,input_sha=hashlib.sha256((out/'inputs.jsonl').read_bytes()).hexdigest());(out/'summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary))
if label=='B':assert not bad and i+1==n and set(flights)<={2,3},summary
