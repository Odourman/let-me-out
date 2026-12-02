"""Native directed movement/phase tests, with actual controller input after fixture setup."""
import argparse,hashlib
from pathlib import Path
from time import monotonic
from collections import Counter
from PIL import Image,ImageDraw
from capture import BIN,Session,record
from replay import peek
from phase import symbols,stop_at
from prove_progression import frame,walkable
from map_bank import load_maps
from build import ROOT,HERE
from aperture_audit import native_picture
from pixels import YELLOW,colored,expected_mask
from animation_oracle import ENABLED,player_mask
p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('out',type=Path);a=p.parse_args()
assert ENABLED
rom=a.rom.resolve();out=a.out.resolve();out.mkdir(parents=True,exist_ok=False)
maps=list(load_maps(ROOT,HERE).values())
dirs={'R':(1,0,8),'L':(-1,0,4),'D':(0,1,2),'U':(0,-1,1),'RU':(1,-1,9),'RD':(1,1,10),'LU':(-1,-1,5),'LD':(-1,1,6)}
names={'R':'RIGHT','L':'LEFT','D':'DOWN','U':'UP'}
counts=Counter();crops={};cases=[]
for name,(dx,dy,aim) in dirs.items():
    def find(kind):
        for room,rows in enumerate(maps):
            for y in range(12,154):
                for x in range(8,145):
                    if not walkable(rows,(x,y)):continue
                    p=(x,y)
                    def moved(p):
                        x,y=p
                        if dx and walkable(rows,(x+dx,y)):x+=dx
                        if dy and walkable(rows,(x,y+dy)):y+=dy
                        return x,y
                    n=moved(p)
                    d=abs(n[0]-x)+abs(n[1]-y)
                    if kind=='blocked' and d==0:return room,p
                    if kind=='partial' and d==1:return room,p
                    if kind=='free':
                        q=p
                        for _ in range(12):
                            n=moved(q)
                            if n!=(q[0]+dx,q[1]+dy):break
                            q=n
                        else:return room,p
        raise AssertionError((name,kind,'no legal fixture'))
    for kind in ['free','blocked']+(['partial'] if dx and dy else []):
        room,pos=find(kind);cases.append((name,kind,room,pos))
record('identity',sha256=hashlib.sha256(rom.read_bytes()).hexdigest())
video=symbols(rom.parent/'video.sym')
with Session([str(BIN),'HEADLESS',str(rom)],'player-walk-directed',session_limit=420) as s:
    s.receive(monotonic()+30)
    for _ in range(24):s.command('STEP FRAME')
    s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
    def input_for(d='',fire=False):
        for k,v in names.items():s.command('STICK LEFT '+('' if k in d else 'NO')+v)
        s.command('STICK LEFT '+('FIRE' if fire else 'NOFIRE'))
    def state():return peek(s,[0x80,0x81,0x82,0x84,0x85,0x86,0x87])
    def fixture(room,pos):
        input_for()
        data={0xa9:0,0xac:3,0xba:room,0x80:pos[0],0x81:pos[1],0x82:8,0x83:0,0x84:0,0x88:0,0xaf:0,0xb2:0,0xb3:0,0xa6:1,0x90:1,**{0xa0+i:0 for i in range(5)}}
        for addr,val in data.items():s.command(f'POKE 0x{addr:04x} 0x{val:02x}')
        # Like probe_aggression_speed, dispatch to the intended map at the normal frame boundary.
        s.command('STEP FRAME')
        s.command('STEP FRAME')
    def one(name,kind,i):
        before=state();bounds=frame(s,counts);after=state()
        assert counts.get(262,0)==sum(counts.values()),counts
        x,y,aim,shot,bx,by,_=before
        mask=expected_mask(player_mask(aim),x,y+13);missile={(bx,by+13)} if shot else set()
        im=out/f'{name}-{kind}-{i}.png';s.command(f'SCREENSHOT {im}');rgb=native_picture(im,bounds)
        yellow=colored(rgb,YELLOW);missing=len(mask-yellow);extra=len(yellow-mask-missile)
        distance=abs(after[0]-x)+abs(after[1]-y);expected_phase=((aim>>4)+distance)&15
        record('player_frame',name=name,kind=kind,i=i,before=before,after=after,distance=distance,expected_counter=expected_phase,missing=missing,extra=extra,phase=aim>>7)
        assert not missing and not extra,(name,kind,i,missing,extra)
        assert distance<=2 and after[2]>>4==expected_phase,(name,kind,i,before,after)
        if kind=='free':
            dx,dy,_=dirs[name];assert after[:2]==[x+dx,y+dy],(name,kind,before,after)
            key=(name,aim>>7)
            if key not in crops:
                native=Image.new('RGB',(160,214));native.putdata(rgb);crops[key]=native.crop((x,y+13,x+8,y+22))
        elif kind in ('blocked','idle','fire'):assert distance==0,(name,kind,before,after)
        elif kind=='partial':assert distance==1,(name,kind,before,after)
        if kind=='fire' and i==0:assert after[6]==dirs[name][2],(name,before,after)
        return distance
    for name,kind,room,pos in cases:
        fixture(room,pos);input_for(name)
        for i in range(12 if kind=='free' else (1 if kind=='partial' else 4)):one(name,kind,i)
        if kind=='free':
            input_for()
            for i in range(3):one(name,'idle',i)
            # Original firing semantics: move disabled while FIRE held; direction is still aimed.
            input_for(name,True)
            for i in range(3):one(name,'fire',i)
            input_for()
            one(name,'released',0)
    assert len(crops)==16,len(crops)
    record('player_walk_summary',cases=len(cases),phases=len(crops),raster=dict(counts),status='directed actual movement and raster')
canvas=Image.new('RGB',(450,8*112),(16,16,16));d=ImageDraw.Draw(canvas)
for i,name in enumerate(dirs):
    d.text((10,i*112+40),name,fill='white')
    for j in range(2):canvas.paste(crops[name,j].resize((80,90),Image.Resampling.NEAREST),(120+j*130,i*112+8))
canvas.save(out/'native-player-walk-montage.png')
