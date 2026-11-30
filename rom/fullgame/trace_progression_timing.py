"""Replay a frame window with VSYNC, VBLANK and overscan timing checkpoints."""
import argparse
import json
from pathlib import Path
from time import monotonic

from capture import BIN, Session, record
from phase import stop_at, symbols

p=argparse.ArgumentParser()
p.add_argument("log", type=Path)
p.add_argument("rom", type=Path)
p.add_argument("symbols", type=Path)
p.add_argument("target", type=int)
a=p.parse_args()
syms=symbols(a.symbols)
with Session([str(BIN),"HEADLESS",str(a.rom.resolve())],"timing-isolation") as s:
    s.receive(monotonic()+30)
    index=0
    for line in a.log.open():
        data=json.loads(line)
        if data.get("event")!="tx":
            continue
        cmd=bytes.fromhex(data["hex"]).decode().rstrip("\x04")
        if cmd.startswith("STICK LEFT "):
            s.command(cmd)
        if cmd!="STEP FRAME":
            continue
        index+=1
        if index not in (a.target-1,a.target,a.target+1):
            s.command(cmd)
        else:
            for label in ("RoomFinishAfterSync", "Overscan", "Frame", "BlankWait"):
                record("trace", frame=index, label=label, beam=stop_at(s,syms[label]),
                       cpu=s.command("CPU").decode().strip(), timer=s.command("RIOT TIMER").decode().strip())
            s.command(cmd)
            record("trace_frame", frame=index, tv=s.command("TV FRAME").decode().strip())
        if index>a.target:
            break
