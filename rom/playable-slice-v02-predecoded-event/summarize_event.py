"""Summarize coordinates and regressions from an extracted evidence bundle."""
from argparse import ArgumentParser
import json
from pathlib import Path
from aperture_audit import native_picture
from pixels import BROWN, colored

p = ArgumentParser()
p.add_argument("runs", type=Path)
a = p.parse_args()

def pixels(mode, edge, case):
    folder = a.runs / str(mode) / edge
    rows = (json.loads(line) for line in (folder / f"{case}.jsonl").open())
    result = next(row for row in rows if row["event"] == "pixels")
    return result, native_picture(folder / case / "frame.png", result["aperture"])

for edge in ("top", "bottom"):
    for mode, case, control in ((6, "left", "left"), (7, "pf2", "pf2"),
                                (8, "pf1", "pf1"), (10, "pf2-early-shot", "pf2"),
                                (10, "pf2-late-shot", "pf2")):
        result, img = pixels(mode, edge, case)
        _, reference = pixels(0, edge, control)
        wall, baseline = (colored(frame, BROWN) for frame in (img, reference))
        print(json.dumps(dict(mode=mode, edge=edge, case=case,
                              missing_pf=sorted(baseline-wall), extra_pf=sorted(wall-baseline),
                              **{k:result[k] for k in ("key","player","missile","npc","scanlines")})))
