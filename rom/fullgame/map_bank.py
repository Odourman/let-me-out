"""Pack the four frozen maps into independent page-addressed collision data."""
import json
import os
from hashlib import sha256
from hashlib import sha1
from pathlib import Path

MAPS = ("A_OPEN_01","B_OPEN_02","C_OPEN_01","D_OPEN_01")

def load_maps(root: Path, here: Path):
    maps = json.loads((root/"design/OPEN_ROOMS_V019_40x22_CANDIDATES.json").read_text())["maps"]
    by_id = {room["id"]: room["grid"] for room in maps}
    raw = (here/"evidence/B_OPEN_02.json").read_bytes()
    assert sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() == "c32fc656fb5c60d16a5b73e4cea75f86df3e9621"
    by_id["B_OPEN_02"] = json.loads(raw)["grid"]
    if os.environ.get("LMO_B_GEOMETRY", "0") == "1":
        revised = (here/"evidence/B_OPEN_02_XV_B_ONLY.json").read_bytes()
        assert sha256(revised).hexdigest() == "dae366c0e297e9ae048ddbf54c6b04c4c109f538b4d2fb195fea387cbb710ba4"
        by_id["B_OPEN_02"] = json.loads(revised)["grid"]
    return {name: [row.replace('D', '#') for row in by_id[name]] for name in MAPS}

def write_maps(root: Path, here: Path):
    by_id = load_maps(root, here)
    asm = []
    for page, name in enumerate(MAPS, 0xf2):
        rows = by_id[name]
        assert len(rows)==22 and all(len(row)==40 for row in rows)
        packed = [sum((cell=="#")<<k for k,cell in enumerate(row[x:x+8]))
                  for row in rows for x in range(0,40,8)]
        assert ["".join("#" if v&(1<<i) else "." for v in packed[y:y+5] for i in range(8))
                for y in range(0,len(packed),5)]==rows
        asm.extend((f" ORG ${page:02x}00",f"Collision{name}:"))
        for i in range(0,len(packed),10):
            asm.append(" byte "+",".join(str(v) for v in packed[i:i+10]))
    (here/"rooms.inc").write_text("\n".join(asm)+"\n")
    first_other = asm.index(" ORG $f300")
    replacements = {" ORG $f300":" ORG $fa00", " ORG $f400":" ORG $fb00",
                    " ORG $f500":" ORG $fc00"}
    progression_pages = {f" ORG ${page:02x}00": f" ORG ${page+7:02x}00" for page in range(0xf2, 0xf6)}
    (here/"progression_collision.inc").write_text("\n".join(
        progression_pages.get(line, line) for line in asm) + "\n")
    (here/"logic_rooms.inc").write_text("\n".join(
        replacements.get(line, line) for line in asm[first_other:])+"\n")
