"""Identify exact map transitions the current packed PF pages cannot serve."""
from build import ROOT, HERE
import json

wanted = ("A_OPEN_01", "B_OPEN_02", "C_OPEN_01", "D_OPEN_01")
maps = json.loads((ROOT / "design/OPEN_ROOMS_V019_40x22_CANDIDATES.json").read_text())["maps"]
packed_holes = (range(9, 32), range(65, 112), range(121, 144), range(145, 168))
for name in wanted:
    grid = (json.loads((HERE / "evidence/B_OPEN_02.json").read_text())["grid"]
            if name == "B_OPEN_02" else next(m["grid"] for m in maps if m["id"] == name))
    normalized = [row.replace("D", "#") for row in grid]
    switches = {8*i for i in range(1, len(grid)) if normalized[i] != normalized[i-1]}
    print(json.dumps(dict(room=name,
                          symmetric=all(row == row[::-1] for row in normalized),
                          transitions=sorted(switches),
                          packed_conflicts=sorted(y for y in switches if any(y in h for h in packed_holes)))))
