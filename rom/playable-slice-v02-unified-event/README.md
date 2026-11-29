# V02 unified runtime R2 · TEST ONLY

Start `f2efe6e8fad63f7601f0a86175c22dde6cc9b7d3`. Use DASM 2.20.14.1,
Gopher2600 v0.57.2 and stock Stella 6.7.1 at the ENV-01 paths.
The TOP and BOTTOM binaries use the same runtime packet selector.
`--event 13` is the separate BOTTOM spacing experiment. `--event 0`
builds the timer-only control.

```bash
cd rom/playable-slice-v02-unified-event
for edge in top bottom; do
  python build.py --edge "$edge" --blink 8 --event 12
  cmp "let-me-out-v02-brown-door-$edge.bin" "results/$edge/let-me-out-v02-brown-door-$edge.bin"
done
python build.py --edge bottom --blink 8 --event 13
cmp let-me-out-v02-brown-door-bottom.bin results/spacing-bottom/let-me-out-v02-brown-door-bottom.bin
sha256sum -c SHA256SUMS

python door_trial.py results/bottom/let-me-out-v02-brown-door-bottom.bin \
  /tmp/lmo-r2-natural-bottom bottom --cold --blink 8 --pickup off --lure --visit 24 --trace-entry R2KernelSM52
python door_trial.py results/top/let-me-out-v02-brown-door-top.bin \
  /tmp/lmo-r2-natural-top top --cold --blink 8 --pickup off --lure --visit 24 --trace-entry R2KernelSM52
python door_trial.py results/spacing-bottom/let-me-out-v02-brown-door-bottom.bin \
  /tmp/lmo-r2-spacing-bottom bottom --cold --blink 8 --pickup off --lure --visit 60 --trace-entry R2KernelSM46
python check_event.py results/top/let-me-out-v02-brown-door-top.bin \
  /tmp/lmo-r2-wall-shot pf2-early-shot --trace
python route_diff.py results/top/let-me-out-v02-brown-door-top.bin \
  ../playable-slice-v02-multirow-key/evidence/route/original-input.jsonl
bash stella_play.sh results/top/let-me-out-v02-brown-door-top.bin /tmp/lmo-r2-stella 199 record
```

Use a previously unused capture directory. Extract the raw archive to
replay scoring with `score_natural.py LOG IMAGE_DIRECTORY`. The 600-frame
comparison inputs are the edge-specific `8/*-standard` images in the
timer control's `evidence/run-8.tar.gz`. All paths above are independent
of the archived evidence and can be regenerated from the ROM.
