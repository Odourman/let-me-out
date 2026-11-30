"""CPU-level fixture for the real cross-bank collision routine."""
from argparse import ArgumentParser
from pathlib import Path
from time import monotonic
from build import ROOT, HERE
from capture import BIN, Session, record
from map_bank import MAPS, load_maps
from phase import stop_at, symbols

p=ArgumentParser()
p.add_argument("rom",type=Path)
p.add_argument("--whole-symbols", type=Path)
p.add_argument("--progression", action="store_true")
a=p.parse_args()
whole = symbols(a.whole_symbols) if a.whole_symbols else None
by_id = load_maps(ROOT, HERE)
cells=[(x,y) for y in range(1,21) for x in range(1,39)
       if len({by_id[m][y][x] for m in MAPS})>1]
samples=cells[::max(1,len(cells)//8)][:8]+[(0,0),(4,1)]
with Session([str(BIN),"HEADLESS",str(a.rom.resolve())],"banked-map-fixture") as s:
    s.receive(monotonic()+30)
    for i,name in enumerate(MAPS):
        for x,y in samples:
            s.command(f"CARTRIDGE SETBANK {2 if whole else 1}")
            s.command(f"POKE 0x00ba 0x{i:02x}")
            s.command(f"CPU SET A {4*x}")
            s.command(f"CPU SET Y {8*y}")
            if whole:
                s.command(f"CPU SET PC 0x{whole['HitPoint']}")
                labels = ("Wall", "Open")
                if a.progression:
                    s.command("POKE 0x00d9 0x00")
                    s.command(f"POKE 0x00da 0x{0xf9+i:02x}")
                    labels = ("IndexedWall", "IndexedOpen")
                addresses = [whole[label] for label in labels]
                for addr in addresses:
                    s.command(f"BREAK PC 0x{addr}")
                answer=s.command("RUN").decode()
                assert any(f"break on PC->0x{addr}" in answer for addr in addresses)
                s.command("DROP BREAK 1")
                s.command("DROP BREAK 0")
                for _ in range(2 if a.progression else 1):
                    s.command("STEP INSTRUCTION")
                tv=s.command("TV").decode().strip()
            else:
                s.command("CPU SET PC 0xff30")
                tv=stop_at(s,"ff39")
            status=s.command("CPU").decode().strip()
            carry=status.endswith("C")
            expected=by_id[name][y][x]!="."
            record("wall",room=name,cell=[x,y],carry=carry,expected=expected,cpu=status,tv=tv)
            assert carry==expected
            assert f"Y={8*y:02x}" in status
