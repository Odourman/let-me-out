from pathlib import Path
import json,hashlib
from PIL import Image
exec(Path('stella_frontend.py').read_text())
core.health_finish.argtypes=[C.c_char_p];core.health_finish(b'/dev/null')
core.retro_health_scanlines.restype=C.c_uint
cases=[]
for i in range(12):tick()
for i in range(count):
 # Diagnostic injection only: compare displayed GAME OVER assets at same score / best.
 # Vary each digit, BCD hundreds, and room video bank.
 hues=[0x00,0x01,0x12,0x23,0x34,0x45,0x56,0x67,0x78,0x89,0x90,0x99]
 score=(hues[i%12],hues[(i+3)%12],(i//2)%7)
 best=(hues[(i+8)%12],hues[(i+5)%12],(i+2)%7)
 wr(0xa9,0);wr(0xac,0);wr(0xb3,0);wr(0xba,i%4)
 wr(0xe0,*score);wr(0xc8,best[0]);wr(0xcf,best[1]);wr(0xd6,best[2])
 for z in range(3):tick()
 assert core.retro_health_scanlines()==262
 cases.append([i,score,best,hashlib.sha256(last).hexdigest()])
 if i in (0,1,7):Image.frombytes('RGB',tuple(geometry),last,'raw','BGRX').save(out/f'gameover-{i}.png')
pcm.close()
(out/'gameover.json').write_text(json.dumps(cases,indent=2))
