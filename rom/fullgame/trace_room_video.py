"""Trace bank-3 PF writes and score a same-Y crowd in a separate fixture."""
import argparse
from collections import Counter
from pathlib import Path
from time import monotonic

from build import HERE, ROOT
from capture import BIN, Session, record
from map_bank import load_maps
from phase import stop_at, symbols
from prove_progression import audit, carry_fixture
from replay import peek

p = argparse.ArgumentParser()
p.add_argument("rom", type=Path)
p.add_argument("symbol_file", type=Path)
p.add_argument("out", type=Path)
p.add_argument("edge", choices=("top", "bottom"))
p.add_argument("--logic-symbols", type=Path)
a = p.parse_args()
a.out.mkdir(parents=True, exist_ok=False)
syms = symbols(a.symbol_file)
with Session([str(BIN), "HEADLESS", str(a.rom.resolve())], "room-video-trace") as s:
    s.receive(monotonic() + 30)
    for _ in range(24):
        s.command("STEP FRAME")
    counts = Counter()
    carry_fixture(s, a.edge, counts)
    s.command("STICK LEFT NOUP")
    s.command("STICK LEFT NODOWN")
    s.command("STEP FRAME")
    assert peek(s, [0xba]) == [1]
    for name, instructions in (("FirstInteriorRow", 7), ("WallScanline", 24)):
        beam = stop_at(s, syms[name])
        record("wall_trace_entry", path=name, pc=syms[name], tv=beam)
        for _ in range(instructions):
            cpu = s.command("CPU").decode().strip()
            before = s.command("TV").decode().strip()
            response = s.command("STEP INSTRUCTION").decode().strip()
            record("wall_trace_step", path=name, cpu=cpu, tv=before, step=response)
    if a.logic_symbols:
        logic = symbols(a.logic_symbols)
        s.command("STICK LEFT RIGHT")
        beam = stop_at(s, logic["IndexedOpen"])
        record("collision_stack_sample", tv=beam, cpu=s.command("CPU").decode().strip(),
               room=peek(s, [0xba])[0])
        s.command("STICK LEFT NORIGHT")
    for base, values in ((0x91, (20,44,68,92,116)), (0x96, (86,)*5), (0x9b, (0,0,4,8,12))):
        for addr, value in enumerate(values, base):
            s.command(f"POKE 0x{addr:04x} 0x{value:02x}")
    s.command("POKE 0x0080 0x0c")
    s.command("POKE 0x0081 0x22")
    s.command("STEP FRAME")  # Finish the pre-fixture frame before scoring.
    audit(s, a.out.resolve(), 1, load_maps(ROOT,HERE)["B_OPEN_02"], counts, "room-b-same-y")
