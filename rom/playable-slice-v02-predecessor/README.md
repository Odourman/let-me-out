# V02 whole predecessor and key transition

Start `677773e505043827b73e30c212da322678ec9d98`. Use DASM 2.20.14.1,
Gopher2600 v0.57.2 and stock Stella 6.7.1 at the ENV-01 prefix.

Mode 14 combines the existing unified renderer with an optional bank-1
packet for the SM46 predecessor. Mode 15 is the rejected unrestricted
floor-key assist. Mode 16 is the rejected floor assist gated to PY151.
Mode 17 stages the natural assist P0 mask in bank 1 and remains rejected.
Modes 12 and 13 rebuild the original unified and spacing controls.

```bash
cd rom/playable-slice-v02-predecessor
for mode in 14 15 16 17; do
  for edge in top bottom; do
    python build.py --edge "$edge" --blink 8 --event "$mode"
    cmp "let-me-out-v02-brown-door-$edge.bin" "results/$mode/$edge/let-me-out-v02-brown-door-$edge.bin"
  done
done
sha256sum -c SHA256SUMS
python door_trial.py results/14/bottom/let-me-out-v02-brown-door-bottom.bin \
  /tmp/lmo-predecessor bottom --cold --blink 8 --pickup off --lure --visit 60 --trace-entry R2Predecessor
python check_event.py results/14/bottom/let-me-out-v02-brown-door-bottom.bin \
  /tmp/lmo-predecessor-trace lure-bottom --trace
python score_natural.py /tmp/raw.jsonl /tmp/lmo-predecessor
bash stella_play.sh results/14/top/let-me-out-v02-brown-door-top.bin /tmp/lmo-stella 202 record
```

Redirect the joystick run's stdout to the JSONL supplied to the pixel
scorer. Create a new capture directory per invocation. The archived runs
preserve RGB PNGs, CPU/TIA/PTY traces and failures. The paired standard
reference comes from the inherited overscan-only run archived as
`../playable-slice-v02-overscan-fix/evidence/run-8.tar.gz`.
