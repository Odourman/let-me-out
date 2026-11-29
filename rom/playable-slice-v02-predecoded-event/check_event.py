"""Exercise directed R2 fixtures with actual gameplay bank and original assets."""
from argparse import ArgumentParser
from pathlib import Path
from time import monotonic

from aperture_audit import TV, native_picture
from audit import KEY
from capture import BIN, Session, record
from phase import stop_at, symbols
from pixels import PLAYER, WHITE, YELLOW, BROWN, colored, expected_mask, masks_for_project

cases = {
    "left": (24,151,85,153,149,0),
    "x88": (24,151,88,153,149,0),
    "near": (60,151,85,153,149,0),
    "right": (104,151,85,153,149,0),
    "shifted": (104,146,85,148,144,0),
    "pf1": (104,142,85,142,138,0),
    "pf2": (24,116,85,118,114,0),
    "pf2-early-shot": (24,116,85,118,114,119),
    "pf2-late-shot": (24,116,85,118,114,123),
    "early-shot": (24,151,85,153,149,154),
    "late-shot": (104,151,85,153,149,158),
}
p = ArgumentParser()
p.add_argument("rom", type=Path)
p.add_argument("out", type=Path)
p.add_argument("case", choices=cases)
p.add_argument("--off", action="store_true")
p.add_argument("--trace", action="store_true")
a = p.parse_args()
a.out.mkdir(parents=True)
px, py, kx, ky, sy, shot = cases[a.case]
rom = a.rom.resolve()
edge = rom.stem.rsplit("-",1)[-1]
video = symbols(rom.with_name(f"{edge}-video.sym"))
logic = symbols(rom.with_name(f"{edge}-logic.sym"))
with Session([str(BIN), "HEADLESS", str(rom)], a.case) as s:
    s.receive(monotonic()+30)
    for _ in range(24):
        s.command("STEP FRAME")
    data = {0xb3:1,0x80:px,0x81:py,0x84:int(bool(shot)),0x85:32 if a.case.endswith("early-shot") else 120,0x86:shot,
            0xaf:1,0xae:4,0xb0:kx,0xb1:ky,
            **dict(zip(range(0x91,0x96),(63,97,83,59,kx))),
            **dict(zip(range(0x96,0x9b),(30,65,85,sy,ky))),
            **dict(zip(range(0xa0,0xa5),(255,255,255,255,0)))}
    for address, value in data.items():
        s.command(f"POKE 0x{address:04x} 0x{value:02x}")
    for _ in range(3):
        s.command("STEP FRAME")
    stop_at(s,video["Frame"])
    s.command(f"POKE 0x0090 0x{8 if a.off else 0:02x}")
    active = not a.off and (("R2Kernel" in logic) and
        ((int(video["R2_EVENT"],16)==7 and a.case=="pf2") or
         (int(video["R2_EVENT"],16)==8 and a.case=="pf1") or
         int(video["R2_EVENT"],16) in (9,10) and bool(shot) or int(video["R2_EVENT"],16)==11 or int(video["R2_EVENT"],16)==6 and not shot and a.case not in ("pf1","pf2")))
    checks = [(video,"FinishHorizontal")]
    if active:
        checks.append((video,"R2Ready"))
    checks.append((video,"BlankWait"))
    if active:
        checks += [(logic,"R2Kernel88" if kx==88 else "R2Kernel"), (logic,"R2ExitSwitch")]
    for symbols_, label in checks:
        stamp = (s.command("TV").decode().strip() if label=="R2ExitSwitch" and a.trace
                 else stop_at(s,symbols_[label]))
        record("timing",stage=label,beam=stamp,timer=s.command("RIOT TIMER").decode().strip(),
               cpu=s.command("CPU").decode().strip())
        if label.startswith("R2Kernel") and a.trace:
            for _ in range(225):
                before = s.command("TV").decode().strip()
                result = s.command("STEP INSTRUCTION").decode().strip()
                after = s.command("TV").decode().strip()
                cpu = s.command("CPU").decode().strip()
                record("instruction", before=before, after=after, cpu=cpu, reply=result)
                if f"PC={logic['R2ExitSwitch']}" in cpu:
                    break
            else:
                raise AssertionError("kernel did not reach the bank exit")
    s.command("STEP FRAME")
    top,bottom,lines = map(int,TV.fullmatch(s.command("TV FRAME").decode()).groups())
    image = a.out.resolve()/"frame.png"
    s.command(f"SCREENSHOT {image}")
    rgb = native_picture(image,(top,bottom))
    yellow, white = colored(rgb,YELLOW), colored(rgb,WHITE)
    key = expected_mask(KEY,kx,ky+15)
    player = expected_mask(PLAYER,px,py+15)
    masks = [expected_mask(m,data[0x91+i],data[0x96+i]+15) for i,m in enumerate(masks_for_project()[:4])]
    missile={(data[0x85],shot+15)} if shot else set()
    record("pixels",key=len(key&yellow), player=len(player&yellow), missile=len(missile&yellow),
           npc=[len(m&white) for m in masks], occlusion=len((masks[3]-white)&player&yellow),
           brown=len(colored(rgb,BROWN)), aperture=[top,bottom], scanlines=lines,
           extra_yellow=sorted(yellow-key-player-missile), extra_white=sorted(white-set.union(*masks)))
