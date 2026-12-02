# Reproduce HEALTH Final C

Product source is unchanged. Check out 84f1dde77609ee88844ca48eda4f149dc8a2c892 in a disposable `build-source` directory. Extract this audit ZIP as its sibling `health-final-c`. Keep these names: the independent scripts resolve the sibling source directory. Use Python3 with Pillow/numpy; CPU-only scripts need py65 1.2.0 at /tmp/health-py65 (`python3 -m pip install --target /tmp/health-py65 py65==1.2.0`).

Install stock Gopher v0.57.2 at /workspace/.g5ar-env01/bin/gopher2600, SHA256 801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da. Compile pinned native DASM e629d260b92dd8d2b5c2ff11cbbc6265ebb46946; pass its path explicitly. Do not patch either emulator for these new runtime tests.

Build from build-source/rom/fullgame twice:
```
python3 build_finish.py --polish --new-gait --aggression 5 --fast-box --animation-polish --curve-audio --music-v4 --fair-key --dual-priority --fast-touch --dasm /path/to/dasm --out /absolute/audit-root/health-final-c/build1
```
Repeat with build2. Hash each ROM against 90c1b4e55da037e12baa970628b7ef9ba9c345f4d644390003f87806845809a3, compare bytes and official.bin.

From the audit root:
```
python3 health-final-c/event_priority_arrival.py > event-priority-replay.jsonl
python3 health-final-c/stack_exit.py > stack-replay.jsonl
python3 health-final-c/health_directed.py > partial-axis-replay.jsonl
python3 health-final-c/cpu_audit.py > cpu-replay.jsonl
python3 health-final-c/cpu_lifecycle.py > cpu-lifecycle-replay.jsonl
```
The event-priority script deliberately records the bug; its exit0 means the reproduction finished, NOT a game PASS. Correct behavior must instead be asserted against K1/priority after a repair: new-key first update score0/key1, next update score50/key2; fatal pickup score unchanged/lives0; fatal pickup at450 score450/lives0/no new life.

From build-source/rom/fullgame, with the corresponding output directory removed or new for scripts requiring a new directory:
```
python3 stress_finish.py /absolute/audit-root/health-final-c/build1/let-me-out.bin 911
python3 stress_finish.py /absolute/audit-root/health-final-c/build1/let-me-out.bin 313
python3 probe_fast_box.py /absolute/audit-root/health-final-c/build1/let-me-out.bin
python3 probe_polish_rules.py /absolute/audit-root/health-final-c/build1/let-me-out.bin /tmp/new-rules
python3 probe_finish_lifecycle.py /absolute/audit-root/health-final-c/build1/let-me-out.bin /tmp/new-lifecycle
python3 prove_boot.py /absolute/audit-root/health-final-c/official.bin /tmp/new-boot
```
Stress scripts stop at the first bad raster but do not inherently exit nonzero; assert completed10000/hist262:9977/bad[] from stress_summary. The first23 frames are excluded by that historical harness, not all claimed as measured262.

Additional developer-supplied scripts actually reused by HEALTH are retained in developer_tools. Use PYTHONPATH pointing at build-source/rom/fullgame; key fixtures additionally require LMO_ANIMATION_POLISH=1 and LMO_CURVE_AUDIO=1. They need a fresh screenshot output directory. `probe_final_fair_keys.py` logs pixel counts but does not assert them; HEALTH explicitly checked all120 rows, expected key sum1120, equal visible key sum1120 and all unexpected/missing metrics0.

The full original native capture and V4c comparison streams remain in verified official Drive archives (refer to report). Extract Final C as developer and V4c as baseline under health-final-c to rerun compare_archives.py. The independent re-run of the developer pixel oracle checks every stored raster hash; it is analysis of genuine archived frames, not a fresh native video run.

Negative infrastructure records: key-fixtures.jsonl was run with the historical sprite oracle instead of the two required version flags; its apparent player mismatch is invalid for this candidate. event-priority.jsonl includes a first fixture placed before leaving the menu; menu digit scratch overwrote NPC coordinates. Use event-priority-arrival.jsonl after the corrected active-game setup. stack-exit.jsonl is the incomplete parity-sensitive observer; use stack-exit-corrected.jsonl and current stack_exit.py. All are retained to make corrections reviewable.

Session cleanup can require SIGTERM then SIGKILL and records status−9. Read assertions/result records before cleanup; do not call a cleanup status a product failure or silently erase it.
