# Let Me Out! fullgame development checkpoint

Baseline `139593764a57ab3c99c8c910c4090ea101dd6ede`. F6/NTSC. Main test build
is event 14, with the proposed 8/4 key cadence inherited for comparison.

```bash
cd rom/fullgame
python build.py --edge top --blink 8 --event 14
python build.py --edge bottom --blink 8 --event 14
cmp let-me-out-v02-brown-door-top.bin results/top/let-me-out-v02-brown-door-top.bin
cmp let-me-out-v02-brown-door-bottom.bin results/bottom/let-me-out-v02-brown-door-bottom.bin
sha256sum -c SHA256SUMS
python prove_forms.py results/top/let-me-out-v02-brown-door-top.bin /tmp/lmo-forms.png
python audit_maps.py
```

For joystick tests use `door_trial.py` with `--cold --blink 8 --pickup off` and
the matching edge argument. Native Gopher and Stella data are in evidence.
The archived DASM listings describe the assembly products before the two
proven duplicate banks are replaced with reserved empty banks at pack time.

## Four-bank reset and indexed map collision checkpoint

The files under results now correspond to `python build.py --edge top --blink 8
--logic-bank2` and the corresponding bottom command. Use the same flag for
binary reproduction. The earlier archived listings are evidence for the earlier
chapter. The updated tests and ROM hashes are under evidence/four-bank and
SHA256SUMS. `prove_boot.py ROM OUT` tests the reset hop with each selected
initial bank. For Stella run `stella_play.sh ROM OUT DISPLAY record` with
`STELLA_STARTBANK` set to the desired numeric bank. The bank-2 map test
takes `prove_map_service.py ROM --whole-symbols map-service.sym` after assembly.
The `--banked-collision` flag builds the rejected per-point-switch architecture.

## Four-room progression candidate

Build one 16 KiB ROM containing A_OPEN_01 → B_OPEN_02 → C_OPEN_01 →
D_OPEN_01. The edge argument selects the provisional door edge for all
four rooms, with the opening centered at X64–95.

```bash
python build.py --edge top --blink 8 --logic-bank2 --progression
python build.py --edge bottom --blink 8 --logic-bank2 --progression
sha256sum -c PROGRESSION_SHA256SUMS
python prove_progression.py let-me-out-v02-brown-door-top.bin /tmp/lmo-top-longplay top
python prove_progression.py let-me-out-v02-brown-door-top.bin /tmp/lmo-top-soak top --fixture
python trace_room_video.py let-me-out-v02-brown-door-top.bin room-video.sym /tmp/lmo-top-trace top
python prove_map_service.py let-me-out-v02-brown-door-top.bin --whole-symbols map-service.sym --progression
```

DASM rewrites the symbol files on each build. Run the trace with symbols
from the matching edge. The longplay uses read-only debugger sampling and
joystick events. The fixture mode preloads a key and the player position
at the door to isolate room initialization, timing and progression.
The frozen checkpoints under `results/top` and `results/bottom` still
rebuild byte-for-byte using the original command without `--progression`.
