"""Control instrument: verify ten individual port signals and diagonal+Fire."""
import argparse,os,subprocess,time,json
from pathlib import Path
from PIL import Image
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('out',type=Path);a=p.parse_args()
out=a.out.resolve();out.mkdir(parents=True,exist_ok=True);shots=out/'shots';shots.mkdir()
env=dict(os.environ,HOME=str(out/'home'),XDG_CONFIG_HOME=str(out/'home'),SDL_VIDEODRIVER='x11',SDL_AUDIODRIVER='dummy');Path(env['HOME']).mkdir()
def run(*cmd):return subprocess.check_output(cmd,env=env,text=True).strip()
def log(event,**kw):print(json.dumps(dict(event=event,**kw)),flush=True)
proc=subprocess.Popen(['stella','-video','software','-audio.enabled','0','-lc','JOYSTICK','-rc','JOYSTICK','-sp','NO','-format','NTSC','-type','4K','-ss1x','1','-sssingle','0','-snapname','rom','-snapsavedir',str(shots),str(a.rom.resolve())],env=env,stdout=(out/'stdout').open('w'),stderr=(out/'stderr').open('w'))
try:
 for i in range(100):
  try:window=run('xdotool','search','--onlyvisible','--pid',str(proc.pid)).splitlines()[0];break
  except (subprocess.CalledProcessError,IndexError):time.sleep(.1)
 else:raise AssertionError('no Stella window')
 run('xdotool','windowfocus','--sync',window);time.sleep(.5)
 def snap(label):
  prev=set(shots.glob('*.png'));run('xdotool','key','F12')
  for _ in range(100):
   f=set(shots.glob('*.png'))-prev
   if f:
    q=next(iter(f))
    try:im=Image.open(q).convert('RGB');im.load();break
    except OSError:pass
   time.sleep(.025)
  else:raise AssertionError('snapshot absent')
  q.rename(out/(label+'.png'))
  # Each 18-line color band is separated by a one-line black boundary.
  w,h=im.size;colors=[im.getpixel((w//2,y)) for y in range(h)]
  groups=[]
  for y,c in enumerate(colors):
   if c==(0,0,0):continue
   if not groups or groups[-1][-1]+1!=y:groups.append([y])
   else:groups[-1].append(y)
  groups=[g for g in groups if len(g)>=10]
  assert len(groups)==10,(label,[(g[0],g[-1]) for g in groups],im.size)
  bandcolors=[colors[g[len(g)//2]] for g in groups]
  log('band_colors',label=label,colors=bandcolors)
  return bandcolors
 neutral=snap('neutral')
 assert len(set(neutral[:5]))==1 and len(set(neutral[5:]))==1 and neutral[0]!=neutral[5],neutral
 keys=['Up','Down','Left','Right','space','y','h','g','j','f']
 for i,key in enumerate(keys):
  run('xdotool','keydown',key);time.sleep(.09);actual=snap('button-'+str(i));run('xdotool','keyup',key);time.sleep(.05)
  assert [j for j in range(10) if actual[j]!=neutral[j]]==[i],(key,actual,neutral)
  assert snap('released-'+str(i))==neutral
 for label,seq,want in [('left-combined',['Up','Right','space'],[0,3,4]),('right-combined',['h','g','f'],[6,7,9])]:
  run('xdotool','keydown',*seq);time.sleep(.1);actual=snap(label);run('xdotool','keyup',*seq)
  assert [i for i in range(10) if actual[i]!=neutral[i]]==want,(label,actual)
 log('portcheck_summary',individual=10,combined=2,release=10,status='PASS')
finally:
 proc.terminate();proc.wait(timeout=10)
