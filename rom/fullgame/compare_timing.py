"""Replay the same cold joystick and frame-step commands on two or more ROMs."""
from argparse import ArgumentParser
import json
from pathlib import Path
from time import monotonic
from concurrent.futures import ThreadPoolExecutor
from aperture_audit import TV
from capture import BIN, Session

p = ArgumentParser()
p.add_argument("input_log", type=Path)
p.add_argument("rom", nargs="+", type=Path)
args = p.parse_args()
commands = []
for line in args.input_log.open():
    row = json.loads(line)
    if row["event"]=="tx":
        command = bytes.fromhex(row["hex"]).decode().rstrip("\x04")
        if command.startswith("STICK LEFT ") or command=="STEP FRAME":
            commands.append(command)

def sample(rom):
    frames = []
    with Session([str(BIN),"HEADLESS",str(rom.resolve())],str(rom.parent),session_limit=600) as s:
        s.receive(monotonic()+30)
        for command in commands:
            s.command(command)
            if command=="STEP FRAME":
                bounds = s.command("TV FRAME").decode()
                lines = int(TV.fullmatch(bounds)[3])
                frames.append(lines)
    return frames

with ThreadPoolExecutor(max_workers=len(args.rom)) as workers:
    observations = list(workers.map(sample,args.rom))
for rom, frames in zip(args.rom, observations):
    print(json.dumps(dict(outcome="replay_timing",rom=str(rom),frames=len(frames),
                         deviations=[(i,n) for i,n in enumerate(frames,1) if i>=24 and n!=262])))
for i,r in enumerate(zip(*observations),1):
    if len(set(r))>1 and i>=24:
        print(json.dumps(dict(outcome="paired_difference",frame=i,scanlines=r)))
