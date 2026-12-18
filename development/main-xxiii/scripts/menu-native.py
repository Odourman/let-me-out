from pathlib import Path
import collections,json,hashlib,struct
from PIL import Image
exec(Path('stella_frontend.py').read_text())
core.health_finish.argtypes=[C.c_char_p]
core.health_finish(b'/dev/null')
core.retro_health_scanlines.restype=C.c_uint
core.retro_health_start_bank.argtypes=[C.c_uint16]
core.retro_health_start_bank.restype=C.c_int
if count in range(4): assert core.retro_health_start_bank(count)==count
result=[]
def go(label, action=(), n=1, save=False):
 keys.clear();keys.update({k:1 for k in action})
 for i in range(n):
  a=tick()
  l=core.retro_health_scanlines()
  result.append([label,i,l,a[0x29],a[3],a[0x2c],a[0x48],a[0x4f],a[0x56],hashlib.sha256(last).hexdigest()])
 if save:Image.frombytes('RGB',tuple(geometry),last,'raw','BGRX').save(out/(label+'.png'))
 return a
def m(a):return a[0x29]&16
def t(a):return a[0x29]&128
a=go('cold-held-both',(0,2),10,True);assert t(a) and not m(a),a.hex()
a=go('release',(),6)
a=go('select-expert',(2,),12,True);assert t(a) and m(a),(a.hex(),result[-30:])
a=go('select-hold',(2,),14);assert t(a) and m(a),(a.hex(),result[-30:])
a=go('release-two',(),5)
a=go('select-classic',(2,),8,True);assert t(a) and not m(a)
a=go('release-three',(),6)
a=go('simultaneous',(0,2),13,True);assert not t(a) and m(a)
a=go('release-four',(),6)
a=go('live-select-ignored',(2,),12);assert not t(a) and m(a)
wr(0xc8,0x45);wr(0xcf,0x23);wr(0xd6,0x01)
a=go('reset-both-held',(0,2,3),12,True);assert t(a) and m(a),(a.hex(),result[-30:])
a=go('reset-release-both-held',(0,2),12);assert t(a) and m(a),(a.hex(),result[-30:])
a=go('all-release',(),6)
a=go('classic-at-title',(2,),9);assert t(a) and not m(a)
a=go('release-five',(),6)
a=go('classic-start',(0,),8,True);assert not t(a) and not m(a)
assert (a[0x48],a[0x4f],a[0x56])==(0x45,0x23,1),(a[0x48],a[0x4f],a[0x56])
wr(0xac,0);wr(0xb3,0);wr(0x83,1)
a=go('gameover-fire-held',(0,),8,True);assert a[0x2c]==0 and not t(a)
a=go('gameover-release',(),8)
a=go('gameover-restart',(0,),10);assert a[0x2c]==3 and not t(a) and not m(a)
assert (a[0x48],a[0x4f],a[0x56])==(0x45,0x23,1)
(out/'states.json').write_text(json.dumps(result,indent=2))
rss=collections.Counter(z[2] for z in result[1:])
assert rss=={262:len(result)-1},rss
print('MENU_NATIVE_PASS',len(result),rss)
pcm.close()
