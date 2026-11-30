"""Summarize physical evidence, including failed tests, without declaring a graphics PASS."""
import json
from pathlib import Path
import sys

root=Path(sys.argv[1])
for log in sorted(root.glob("*.log")):
    events=[]
    for line in log.open():
        try:
            r=json.loads(line)
        except ValueError:
            continue
        if r.get("event") in {"room_audit","open_aperture","room_exit","room_transition","real_key_pixel","wall_trace_entry","wall_trace_step","glyph_deadline","glyph_coverage"} or r.get("outcome") in {"replay_timing","paired_difference"}:
            events.append(r)
    print(json.dumps({"log":log.name,"events":events}))
