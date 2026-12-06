#!/usr/bin/env python3
"""Build native F466 D 2x2 experiment. Never edit production source.
Usage: python3 balance/f466d/build_variants.py /path/to/qualified/dasm /new/output
"""
from pathlib import Path
import tempfile, subprocess, shutil, hashlib, sys
ROOT=Path(__file__).resolve().parents[2]
LAB=Path(__file__).resolve().parent
DASM=Path(sys.argv[1]).resolve(); OUT=Path(sys.argv[2]).resolve()
OUT.mkdir(parents=True,exist_ok=False)
FLAGS="--polish --new-gait --aggression 5 --fast-box --animation-polish --curve-audio --music-v4 --fair-key --dual-priority --fast-touch --event-priority --d3-planner --f-edge --f-horizontal --f-ai --f-four --f-miss --f-tail --f-yellow --f43 --f43-ddr --f44 2 --f45 --f46 1 --f461 --f462 --f463 --f464 --f465 --f466 3".split()
expected={"baseline":"c0e7e27c2ed8aacceac49d2e88a695027afb6ee0483f5e64ea76f31cfdf6a3b9","reward":"de983294ddb6f79481d48fdc65328d0991f56e95cb44862dd6fff02a30e4ca25","late36":"40a309d95c817f1a66715261a39524e094a809cc0df3fb259e640a0c8a243d9d","combined":"cfa61953730424efdd9e94871e8c47270284fbbc777104e046aed669457bf299"}
for name,sha in expected.items():
    for n in (1,2):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            shutil.copytree(ROOT/"rom"/"fullgame",root/"rom"/"fullgame")
            shutil.copytree(ROOT/"design",root/"design")
            src=root/"rom"/"fullgame"
            if name in ("reward","combined"):
                original=(src/"arcade_score.inc").read_text()
                revised=(LAB/"reward"/"arcade_score.inc").read_text()
                assert original.replace("500 + n*1000","300 + n*1000").replace(" cmp #5\n"," cmp #3\n")==revised
                (src/"arcade_score.inc").write_text(revised)
            if name in ("late36","combined"):
                original=(src/"health_collision.inc").read_text()
                revised=(LAB/"late36"/"health_collision.inc").read_text()
                assert original.replace(" byte 0,12,4,8"," byte 0,8,4,8")==revised
                (src/"health_collision.inc").write_text(revised)
            dest=OUT/name/f"build{n}"
            dest.parent.mkdir(parents=True,exist_ok=True)
            with (dest.parent/f"build{n}.log").open("w") as log:
                subprocess.run([sys.executable,"build_finish.py",*FLAGS,"--dasm",str(DASM),"--out",str(dest)],cwd=src,stdout=log,stderr=subprocess.STDOUT,check=True)
            data=(dest/"let-me-out.bin").read_bytes()
            assert len(data)==16384 and hashlib.sha256(data).hexdigest()==sha,(name,n)
    assert (OUT/name/"build1/let-me-out.bin").read_bytes()==(OUT/name/"build2/let-me-out.bin").read_bytes()
    print(name,sha)
