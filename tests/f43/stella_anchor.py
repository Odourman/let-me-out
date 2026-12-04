"""Stock Stella frontend: real X11 keyboard events, automatic screenshot behavior oracle.
No debugger or RAM injection. Time-based input, not a 60fps timing oracle."""
import argparse,hashlib,json,os,subprocess,time
from pathlib import Path
from PIL import Image
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('out',type=Path);p.add_argument('--mode',choices=['auto','forced','wrong-port'],default='auto');p.add_argument('--stella',default='stella');a=p.parse_args()
rom=a.rom.resolve();out=a.out.resolve();out.mkdir(parents=True,exist_ok=True);shots=out/'shots';shots.mkdir()
env=dict(os.environ,HOME=str(out/'home'),XDG_CONFIG_HOME=str(out/'home'),SDL_VIDEODRIVER='x11',SDL_AUDIODRIVER='dummy');Path(env['HOME']).mkdir()
def run(*cmd):return subprocess.check_output(cmd,env=env,text=True).strip()
def log(event,**kw):print(json.dumps(dict(event=event,**kw)),flush=True)
log('identity',sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),mode=a.mode)
args=[a.stella,'-video','software','-audio.enabled','0','-ss1x','1','-sssingle','0','-snapname','rom','-snapsavedir',str(shots)]
if a.mode=='forced':args+=['-lc','JOYSTICK','-rc','JOYSTICK','-sp','NO','-format','NTSC','-type','F6']
if a.mode=='wrong-port':args+=['-lc','JOYSTICK','-rc','JOYSTICK','-sp','YES','-format','NTSC','-type','F6']
with (out/'stdout').open('w') as so,(out/'stderr').open('w') as se:
 proc=subprocess.Popen(args+[str(rom)],env=env,stdout=so,stderr=se)
 try:
  for i in range(100):
   try:window=run('xdotool','search','--onlyvisible','--pid',str(proc.pid)).splitlines()[0];break
   except (subprocess.CalledProcessError,IndexError):time.sleep(.1)
  else:raise AssertionError('no Stella window')
  run('xdotool','windowfocus','--sync',window);time.sleep(.6)
  def shot(label):
   before=set(shots.glob('*.png'));run('xdotool','key','F12')
   for _ in range(100):
    new=set(shots.glob('*.png'))-before
    if new:
     f=next(iter(new))
     try:
      im=Image.open(f).convert('RGB');im.load();break
     except OSError:pass
    time.sleep(.025)
   else:raise AssertionError('snapshot not written')
   f.rename(out/(label+'.png'))
   w,h=im.size
   yellow={(x,y) for y in range(h) for x in range(w) if (lambda c:c[0]>235 and c[1]>235 and c[2]<130)(im.getpixel((x,y)))}
   brown=sum(1 for c in im.getdata() if c[0]>100 and 55<c[1]<170 and c[0]>c[1]+35 and c[2]<85)
   # Player is the 8x9 yellow body, with aspect doubled horizontally.
   cs=[]
   while yellow:
    q=[yellow.pop()];c=set(q)
    for x,y in q:
     for dx in (-1,0,1):
      for dy in (-1,0,1):
       z=x+dx,y+dy
       if z in yellow:yellow.remove(z);q.append(z);c.add(z)
    cs.append(c)
   def box(c):return [min(x for x,y in c),min(y for x,y in c),max(x for x,y in c),max(y for x,y in c)]
   candidates=[c for c in cs if 26<=len(c)<=100 and 6<=box(c)[3]-box(c)[1]<=12 and box(c)[2]-box(c)[0]<=18]
   player=None
   if candidates and brown>3000:
    c=max(candidates,key=len);bounds=box(c)
    # Both standing and horizontal fire have head row $18.
    # Head x=3 in 8-bit sprite, doubled in Stella snapshot.
    # Running poses also share $18 head. Use fixed anchor, not silhouette extrema.
    hx=min(x for x,y in c if y==bounds[1])-6
    player=[hx,bounds[1],hx+15,bounds[3]]
   bullets=[box(c) for c in cs if len(c)<=4 and brown>3000]
   log('snapshot',label=label,size=[w,h],brown=brown,player=player,bullets=bullets)
   return player,bullets,brown
  def press(keys,seconds=.1):
   run('xdotool','keydown',*keys);time.sleep(seconds);run('xdotool','keyup',*keys);time.sleep(.04)
  title=shot('title');assert title[2]<3000,title
  if a.mode=='wrong-port':
   press(['space','Right'],.2);blocked=shot('wrong-port-title');assert blocked[2]<3000,blocked
   press(['f'],.14);start=shot('mapped-right-start');assert start[0],start
   log('stella_summary',mode=a.mode,status='PASS',negative_reproduced=True);sys_exit=True
  else:
   press(['f','j'],.13);neg=shot('right-port-negative');assert neg[2]<3000,neg
   press(['space'],.12);start=shot('started');assert start[0],start
   old=start[0]
   time.sleep(.08);q=shot('neutral')[0];assert q and q[:2]==old[:2],(old,q)
   dirs=[('R',['Right'],1,0),('L',['Left'],-1,0),('D',['Down'],0,1),('U',['Up'],0,-1),('RU',['Right','Up'],1,-1),('LD',['Left','Down'],-1,1),('RD',['Right','Down'],1,1),('LU',['Left','Up'],-1,-1)]
   for label,keys,dx,dy in dirs:
    old=q;press(keys,.10);q=shot(label)[0];assert q,(label,q)
    dd=(q[0]-old[0],q[1]-old[1])
    assert (dd[0]*dx>=2 if dx else abs(dd[0])<=2) and (dd[1]*dy>=2 if dy else abs(dd[1])<=1),(label,old,q,dd)
    log('motion_asserted',direction=label,delta=dd)
   # Reset to ordinary spawn, then fire-right while stationary.
   press(['F2'],.05);q=shot('reset')[0];assert q,q
   run('xdotool','keydown','space');time.sleep(.06);run('xdotool','keydown','Right');time.sleep(.12)
   firing=shot('fire-held');run('xdotool','keyup','Right','space')
   assert firing[0] and abs(firing[0][0]-q[0])<=2 and abs(firing[0][1]-q[1])<=1,(q,firing)
   assert any(b[0]>firing[0][2]+1 for b in firing[1]),firing
   press(['Right'],.1);released=shot('release-move')[0];assert released and released[0]>firing[0][0]+2,(released,firing)
   press(['F2'],.05);reset=shot('reset-again')[0];assert reset and abs(reset[0]-q[0])<=2 and abs(reset[1]-q[1])<=1,(q,reset)
   log('stella_summary',mode=a.mode,directions=8,neutral=True,fire_visible=True,wrong_port_negative=True,reset=True,status='PASS')
 finally:
  proc.terminate();proc.wait(timeout=10)
