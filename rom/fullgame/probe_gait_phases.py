"""Directed native raster capture of both gait phases for all four forms."""
import argparse,json
from pathlib import Path
from time import monotonic
from capture import Session,BIN,record
from phase import symbols,stop_at
from replay import peek
from prove_progression import walkable
from map_bank import load_maps
from build import ROOT,HERE
from aperture_audit import native_picture,TV
from pixels import WHITE,colored,expected_mask
from PIL import Image,ImageDraw
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('out',type=Path);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);out=a.out.resolve()
phases=json.loads((HERE/'aggression_gait.json').read_text())['phases'];rows=list(load_maps(ROOT,HERE).values())[3]
px,py=12,82;x,y=next((x,y) for y in range(90,140) for x in range(80,140) if walkable(rows,(x,y)))
video=symbols(a.rom.parent/'room-video.sym');imgs=[]
with Session([str(BIN),'HEADLESS',str(a.rom.resolve())],'gait-phases',session_limit=120) as s:
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
 for form in range(4):
  for phase in range(2):
   stop_at(s,video['Frame']);data={0xa9:0,0xac:3,0xba:3,0x80:px,0x81:py,0x84:0,0x88:0,0xaf:0,0xb2:0,0xb3:0,0x91:x,0x96:y,0x9b:form*4+phase*16,0xa0:255,0xa1:0,0xa2:0,0xa3:0,0xa4:0,0xa6:1,0x90:1}
   for addr,val in data.items():s.command(f'POKE 0x{addr:04x} 0x{val:02x}')
   s.command('STEP FRAME');s.command('STEP FRAME');tv=TV.fullmatch(s.command('TV FRAME').decode());im=out/f'{form}-{phase}.png';s.command(f'SCREENSHOT {im}');rgb=native_picture(im,(int(tv[1]),int(tv[2])));white=colored(rgb,WHITE);mask=expected_mask(phases[form][phase],x,y+13);record('phase_capture',form=form,phase=phase,expected=len(mask),visible=len(mask&white),extra=len(white-mask),scanlines=int(tv[3]),position=[x,y]);native=Image.new('RGB',(160,214));native.putdata(rgb);crop=native.crop((x,y+13,x+8,y+22));imgs.append(crop)
canvas=Image.new('RGB',(520,560),(20,20,20));d=ImageDraw.Draw(canvas);names=['Stor man','Stor kvinna','Liten man','Liten kvinna']
for i in range(4):
 d.text((12,i*140+8),names[i],fill='white');d.text((180,i*140+8),'Fas 1',fill='white');d.text((345,i*140+8),'Fas 2',fill='white');
 for j in range(2):canvas.paste(imgs[i*2+j].resize((96,108),Image.Resampling.NEAREST),(180+j*165,i*140+26))
canvas.save(out/'native-gait-montage.png')
