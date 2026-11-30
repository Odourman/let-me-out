"""Score floor-key RGB using a recorded no-POKE joystick run."""
import argparse
import json
from pathlib import Path
from time import monotonic

from aperture_audit import TV, native_picture
from audit import KEY
from capture import BIN, Session, record
from map_bank import MAPS
from pixels import PLAYER, WHITE, YELLOW, colored, expected_mask
from prove_progression import SHAPES
from replay import peek

p = argparse.ArgumentParser()
p.add_argument("rom", type=Path)
p.add_argument("inputs", type=Path)
p.add_argument("out", type=Path)
a = p.parse_args()
a.out.mkdir(parents=True, exist_ok=False)
out = a.out.resolve()
counts = dict.fromkeys(range(4), 0)
with Session([str(BIN), "HEADLESS", str(a.rom.resolve())], "floor-key-replay") as s:
    s.receive(monotonic()+30)
    index = 0
    prior = None
    prior_objects = None
    for line in a.inputs.open():
        row = json.loads(line)
        if row.get("event") != "tx":
            continue
        command = bytes.fromhex(row["hex"]).decode().rstrip("\x04")
        if command.startswith("STICK LEFT "):
            s.command(command)
        if command != "STEP FRAME":
            continue
        s.command(command)
        index += 1
        state, objects = prior, prior_objects
        prior = peek(s, (0xba, 0xaf, 0xb0, 0xb1, 0x90, 0x80, 0x81, 0x84, 0x85, 0x86))
        prior_objects = peek(s, range(0x91, 0xa5)) if prior[1] & 0x7f == 1 else None
        if state is None:
            continue
        room, key, x, y, clock, px, py, shot, bx, by = state
        if key & 0x7f != 1 or counts[room] >= 12:
            continue
        counts[room] += 1
        bounds = TV.fullmatch(s.command("TV FRAME").decode())
        assert bounds
        image = out / f"{room}-{index:04d}.png"
        s.command(f"SCREENSHOT {image}")
        rgb = native_picture(image, (int(bounds[1]), int(bounds[2])))
        yellow = colored(rgb, YELLOW)
        white = colored(rgb, WHITE)
        npc_masks = [expected_mask(SHAPES[(form >> 2) & 3], nx, ny+15)
                     for nx, ny, form, life in zip(objects[:5], objects[5:10], objects[10:15], objects[15:])
                     if life == 255]
        key_mask = expected_mask(KEY, x, y+15)
        player = expected_mask(PLAYER, px, py+15)
        missile = {(bx, by+15)} if shot else set()
        record("real_key_pixel", room=MAPS[room], frame=index, phase=clock, key=[x, y],
               player=[px, py], visible=len(key_mask & (yellow - player - missile)),
               player_missing=len(player-yellow), shot=shot,
               npc=[[len(mask & white), len(mask)] for mask in npc_masks],
               npc_extra=len(white-set().union(*npc_masks)),
               extra=len({(xx, yy) for xx, yy in yellow-player-missile-key_mask
                          if x <= xx < x+8 and y+15 <= yy < y+24}), scanlines=int(bounds[3]))
        if all(n >= 12 for n in counts.values()):
            break
