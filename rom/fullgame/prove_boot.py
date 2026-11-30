"""Exercise the reset instruction with each bank initially mapped."""
from argparse import ArgumentParser
from pathlib import Path
from time import monotonic
from capture import BIN, Session, record
from replay import peek

p=ArgumentParser()
p.add_argument("rom", type=Path)
p.add_argument("out", type=Path)
a=p.parse_args()
a.out.mkdir(parents=True)
rom=a.rom.resolve()
states=[]
for i in range(4):
    with Session([str(BIN),"HEADLESS",str(rom)],f"initial-bank-{i}") as s:
        s.receive(monotonic()+30)
        pc=s.command("CPU").decode()
        assert "PC=ff80" in pc,pc
        s.command(f"CARTRIDGE SETBANK {i}")
        before=s.command("CARTRIDGE").decode()
        s.command("STEP INSTRUCTION")
        after=s.command("CARTRIDGE").decode()
        landing=s.command("CPU").decode()
        assert "PC=ff83" in landing,landing
        s.command("STEP INSTRUCTION")
        cpu=s.command("CPU").decode()
        assert "PC=f000" in cpu,cpu
        for _ in range(48):
            s.command("STEP FRAME")
        tv=s.command("TV FRAME").decode()
        assert "total: 262" in tv,tv
        ram=peek(s,[0x80,0x81,0xac,0xaf,*range(0xa0,0xa5)])
        assert ram[:4]==[12,82,3,0] and ram[4:]==[255]*5,ram
        image=a.out.resolve()/f"bank-{i}.png"
        s.command(f"SCREENSHOT {image}")
        states.append(image.read_bytes())
        record("boot",initial=i,before=before,after=after,landing=landing,cpu=cpu,tv=tv,ram=ram)
assert all(state==states[0] for state in states[1:])
