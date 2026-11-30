"""Record actual Gopher screenshot frames from a no-POKE cold joystick replay.
Every second NTSC frame retained, no interpolation. Video only, no synthetic audio.
"""
import argparse,json,subprocess
from pathlib import Path
from time import monotonic
from capture import BIN, Session, record
from aperture_audit import TV,native_picture
from replay import peek
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('input_log',type=Path);p.add_argument('out',type=Path);a=p.parse_args();a.out.mkdir(parents=True);out=a.out.resolve()
frames=0;captured=0
proc=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','160x214','-r','30000/1001','-i','-','-vf','scale=640:856:flags=neighbor,setsar=1','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',str(out/'gameplay-silent.mp4')],stdin=subprocess.PIPE)
try:
 with Session([str(BIN),'HEADLESS',str(a.rom.resolve())],'video-replay',session_limit=600) as s:
  s.receive(monotonic()+30)
  for line in a.input_log.open():
   row=json.loads(line)
   if row.get('event')!='tx':continue
   cmd=bytes.fromhex(row['hex']).decode().rstrip('\x04')
   if cmd.startswith('STICK LEFT '):s.command(cmd)
   elif cmd=='STEP FRAME':
    s.command(cmd);frames+=1
    if frames<24 or frames%2:continue
    b=TV.fullmatch(s.command('TV FRAME').decode());assert b and int(b[3])==262
    pic=out/'frame.png';s.command(f'SCREENSHOT {pic}');data=native_picture(pic,(int(b[1]),int(b[2])));proc.stdin.write(bytes(c for px in data for c in px));captured+=1
  record('video_replay_end',frames=frames,captured=captured,ram=peek(s,[0xaa,0xab,0xac,0xba,0xb3]),audio='not recorded')
finally:
 proc.stdin.close();assert proc.wait()==0
 if (out/'frame.png').exists():(out/'frame.png').unlink()
