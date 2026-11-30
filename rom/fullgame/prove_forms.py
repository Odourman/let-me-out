"""Observe live packed forms, motion, display timing and original-mask pixels."""
from argparse import ArgumentParser
from pathlib import Path
from time import monotonic
import json
from aperture_audit import TV, native_picture
from capture import BIN, Session, record
from pixels import ROOT, WHITE, colored, expected_mask
from replay import peek

p=ArgumentParser()
p.add_argument("rom",type=Path)
p.add_argument("image",type=Path)
p.add_argument("--frames",type=int,default=120)
a=p.parse_args()
names=("large_male","large_female","small_male","small_female")
source=json.loads((ROOT/"design/NPC_REFERENCE_8x9_masks.json").read_text())["sprites"]
masks=[[int(v,2) for v in source[n]] for n in names]
with Session([str(BIN),"HEADLESS",str(a.rom.resolve())],"game-forms",session_limit=300) as s:
    s.receive(monotonic()+30)
    for _ in range(24):
        s.command("STEP FRAME")
    first=peek(s,range(0x9b,0xa0))
    forms=[(b>>2)&3 for b in first]
    x0=peek(s,range(0x91,0x96))
    s.command("STICK LEFT RIGHT")
    for i in range(a.frames):
        s.command("STEP FRAME")
        top,bottom,total=map(int,TV.fullmatch(s.command("TV FRAME").decode()).groups())
        record("frame",i=i+1,scanlines=total)
        assert total==262
    last=peek(s,range(0x9b,0xa0))
    assert [(b>>2)&3 for b in last]==forms
    s.command(f"SCREENSHOT {a.image.resolve()}")
    white=colored(native_picture(a.image,(top,bottom)),WHITE)
    xs,ys=peek(s,range(0x91,0x96)),peek(s,range(0x96,0x9b))
    expect=[expected_mask(masks[f],x,y+15) for f,x,y in zip(forms,xs,ys)]
    record("forms",forms=forms,positions_before=x0,positions_after=xs,
           directions_before=[v&3 for v in first],directions_after=[v&3 for v in last],
           pixels=[[len(w&white),len(w)] for w in expect],
           carrier=peek(s,[0xae])[0],frames=a.frames)
