#!/usr/bin/env python3
"""Independent authentic RGB HUD oracle for exact frozen C9 emulator captures.
Synthetic setup is used to reach numeric corner cases; rendered HUD is actual Gopher TIA output.
"""
import sys,re,json,time,hashlib,collections
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'src/fullgame'))
import capture
capture.record=lambda *a,**kwargs:None
from capture import Session
from aperture_audit import native_picture,TV
ROM=R/'rom/let-me-out.bin';G=R/'qualify/gopher-stock'
FONT={0:'111 101 101 101 111',1:'010 110 010 010 111',2:'111 001 111 100 111',3:'111 001 111 001 111',4:'101 101 111 001 001',5:'111 100 111 001 111',6:'111 100 111 101 111',7:'111 001 010 010 010',8:'111 101 111 101 111',9:'111 101 111 001 111'}
assert hashlib.sha256(ROM.read_bytes()).hexdigest()=='e9cfc8f6951a71997d87efdeefa4156044d6494c53d53105ca3c0f20b14899c2'
def peek(s,adrs):return [int(re.search(rb'= 0x([0-9a-f]+)',s.command('PEEK 0x%04x'%x))[1],16) for x in adrs]
def poke(s,d):
 for addr,v in d.items():s.command(f'POKE 0x{addr:04x} 0x{v&255:02x}')
def digit_bytes(score):return [(score%100//10)*16+score%10,((score//1000)%10)*16+(score//100)%10,(score//10000)]
def glyph(digs,starts):
 return {(base+x*4+dx,y) for d,base in zip(digs,starts) for y,row in enumerate(FONT[d].split()) for x,v in enumerate(row) if v=='1' for dx in range(4)}
def check(im,top,bot,score,lives):
 pixels=native_picture(im,(top,bot));hist=collections.Counter(pixels[190*160:]);allowed={(0,0,0),(6,6,6),(199,107,33),(255,255,255),(255,255,0)}
 c=next((color for color,n in hist.most_common() if color not in allowed),None);assert c,(hist.most_common(9),im)
 coords={(x,y) for y in range(190,214) for x in range(160) if pixels[y*160+x]==c}
 offset=min(y for x,y in coords)
 found={(x,y-offset) for x,y in coords if x<80}
 expected=glyph([int(x) for x in f'{score:05d}'],[0,16,32,48,64]);assert found==expected,('SCORE_HUD_MISMATCH',im,score,'extra',len(found-expected),'missing',len(expected-found),offset,c)
 actual_l={(x,y-offset) for x,y in coords if x>=128};target_l=glyph([int(x) for x in f'{lives%100:02d}'],[128,144]);assert actual_l==target_l,('LIVES_HUD_MISMATCH',im,lives,len(actual_l-target_l),len(target_l-actual_l))
 return {'color':c,'origin':offset,'score_pixels':len(found),'life_pixels':len(actual_l)}
D=R/'results/hud';D.mkdir(exist_ok=True)
res=[]
with Session([str(G),'HEADLESS',str(ROM)],'independent-c9-rgb',session_limit=720) as s:
 s.receive(time.monotonic()+35)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
 for room in range(4):
  for S,preview,lives in [(0,0,3),(480,0,3),(480,60,3),(65460,0,99),(65460,60,100),(65535,0,134)]:
   v={0xa9:0,0xba:room,0x80:12,0x81:82,0xaf:2 if preview else 0,0xb2:0,0xb3:0,0xac:lives,0xaa:S&255,0xab:S>>8,0xe3:S//500,0xa4:0x60 if preview else 0,0xf7:0x60 if preview else 0,0x84:0,0x88:0,0x83:0}
   for adr,b in zip([0xe0,0xe1,0xe2],digit_bytes(S)):v[adr]=b
   for i in range(4):v.update({0xa0+i:0 if preview and i==0 else 255,0x91+i:40+i*20,0x96+i:25+i*28,0x9b+i:0})
   poke(s,v)
   s.command('STEP FRAME')
   msg=s.command('TV FRAME').decode();m=TV.fullmatch(msg);assert m,msg
   assert int(m[3])==262,msg
   im=D/f'room{room}-S{S}-preview{preview}-lives{lives}.png';s.command('SCREENSHOT '+str(im))
   actual=min(65535,S+preview);pixel=check(im,int(m[1]),int(m[2]),actual,lives)
   item={'room':room,'permanent':S,'preview':preview,'expected_display':actual,'lives_internal':lives,'observed_lives_hud':lives%100,'raster':262,'pixel_oracle':pixel,'png':str(im.relative_to(R))}
   res.append(item);print('HUD_RGB_PASS',room,S,preview,lives,pixel,flush=True)
(R/'results/c9-hud-independent.json').write_text(json.dumps({'rom_sha256':hashlib.sha256(ROM.read_bytes()).hexdigest(),'cases':len(res),'results':res},indent=2));assert len(res)==24
