"""Replay a joystick trace and log WSYNC-path breakpoints in one frame."""
import argparse
import json
from pathlib import Path
import re
from time import monotonic

from capture import BIN, Session, record
from phase import symbols

parser = argparse.ArgumentParser()
parser.add_argument("log", type=Path)
parser.add_argument("rom", type=Path)
parser.add_argument("symbols", type=Path)
parser.add_argument("target", type=int)
args = parser.parse_args()
syms = symbols(args.symbols)
with Session([str(BIN), "HEADLESS", str(args.rom.resolve())], "raster-replay") as s:
    s.receive(monotonic() + 30)
    index = 0
    for line in args.log.open():
        row = json.loads(line)
        if row.get("event") != "tx":
            continue
        command = bytes.fromhex(row["hex"]).decode().rstrip("\x04")
        if command.startswith("STICK LEFT "):
            s.command(command)
        if command == "STEP FRAME":
            index += 1
            if index == args.target:
                break
            s.command(command)
    assert index == args.target
    names = ("NextRoom", "NpcPreSync", "NpcSetupSync", "GlyphStart",
             "RoomFinishAfterSync", "AssistSync")
    by_addr = {syms[name]: name for name in names}
    for address in by_addr:
        s.command(f"BREAK PC 0x{address}")
    start = None
    for _ in range(225):
        response = s.command("RUN")
        match = re.search(rb"break on PC->0x([0-9a-f]+)", response)
        assert match, response
        stage = by_addr[match[1].decode()]
        tv = s.command("TV").decode().strip()
        frame = int(re.search(r"FR=(\d+)", tv)[1])
        if start is None:
            start = frame
        if frame != start:
            break
        record("raster_step", stage=stage, tv=tv, cpu=s.command("CPU").decode().strip())
        if stage == "RoomFinishAfterSync":
            break
