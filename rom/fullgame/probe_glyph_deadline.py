"""Instruction-by-instruction physical TIA deadline trace of bank-3 glyph setup."""
import argparse
from collections import Counter
from pathlib import Path
import re
from time import monotonic
from capture import BIN, Session, record
from phase import symbols, stop_at
from prove_progression import carry_fixture, frame
from door_trial import controller
from replay import peek

p=argparse.ArgumentParser()
p.add_argument("rom",type=Path)
p.add_argument("symbol_file",type=Path)
p.add_argument("edge",choices=("top","bottom"))
a=p.parse_args()
syms=symbols(a.symbol_file)
def sample(s, label, n):
    tv=s.command("TV").decode().strip()
    cpu=s.command("CPU").decode().strip()
    m=re.search(r"FR=(\d+) SL=(\d+) CL=(-?\d+)",tv)
    assert m,tv
    f,sl,cl=map(int,m.groups())
    pc=re.search(r"PC=([0-9a-f]+)",cpu,re.I)[1].lower()
    record("glyph_instruction",sample=n,label=label,pc=pc,tv=tv,cpu=cpu,cycle=(cl+68)//3)
    return pc,(f,sl,cl),cpu
with Session([str(BIN),"HEADLESS",str(a.rom.resolve())],"glyph-timing") as s:
    s.receive(monotonic()+30)
    for _ in range(24): s.command("STEP FRAME")
    carry_fixture(s,a.edge,Counter())
    controller(s,None)
    s.command("STEP FRAME")
    assert peek(s,[0xba])==[1]
    classes=set()
    for n in range(35):
        stop_at(s,syms["GlyphStart"])
        pc,start,cpu=sample(s,"GlyphStart",n)
        motion=int(re.search(r"A=([0-9a-f]+)",cpu,re.I)[1],16)
        assert pc==syms["GlyphStart"]
        classes.add("zero" if motion==0 else "nonzero")
        seen=[]
        for i in range(38):
            s.command("STEP INSTRUCTION")
            pc,stamp,cpu=sample(s,"step",n)
            seen.append(pc)
            if pc==syms["NextRoom"]:
                f,sl,cl=stamp
                record("glyph_deadline",sample=n,motion=motion,start=start,end=stamp,
                       cycles=((sl-start[1])*228+cl-start[2])//3,
                       same_line=f==start[0] and sl==start[1],
                       hmove_body=syms["GlyphBody"] in seen,visited=seen)
                break
        else: raise AssertionError("glyph path did not reach NextRoom")
        if len(classes)==2 and n>=9: break
    record("glyph_coverage",motion_classes=sorted(classes))
