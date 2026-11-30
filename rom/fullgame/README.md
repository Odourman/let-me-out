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
