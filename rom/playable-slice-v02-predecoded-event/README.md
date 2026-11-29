# V02 R2 predecoded five-row event · TEST ONLY

The timer-repaired V02 source at `d9e8b56359860ebb2f6772fc5b26e8672ee03c02`
is the base. These are playable but restricted test candidates. All game
logic, collision tables, sprite assets, and overscan polling come from that
base. No frozen file is edited.

## Build and reproduce

Use DASM 2.20.14.1, Gopher2600 v0.57.2 and stock Stella 6.7.1. The scripts
use the ENV-01 tool paths under `/workspace/.g5ar-env01/bin`.

```bash
cd rom/playable-slice-v02-predecoded-event
for mode in 6 7 8 9 10 11; do
  for edge in top bottom; do
    python build.py --edge "$edge" --blink 8 --event "$mode"
    cmp "let-me-out-v02-brown-door-$edge.bin" \
        "results/$mode/$edge/let-me-out-v02-brown-door-$edge.bin"
  done
done
sha256sum -c SHA256SUMS

python check_event.py results/6/top/let-me-out-v02-brown-door-top.bin /tmp/r2-left left --trace
python check_event.py results/10/top/let-me-out-v02-brown-door-top.bin /tmp/r2-pf-shot pf2-early-shot --trace
python check_event.py results/11/top/let-me-out-v02-brown-door-top.bin /tmp/r2-x88 x88 --trace
python route_diff.py results/6/top/let-me-out-v02-brown-door-top.bin \
  ../playable-slice-v02-multirow-key/evidence/route/original-input.jsonl
python door_trial.py results/6/top/let-me-out-v02-brown-door-top.bin \
  /tmp/r2-cold top --cold --blink 8 --pickup off
bash stella_play.sh results/6/top/let-me-out-v02-brown-door-top.bin /tmp/r2-stella 195 record
```

Use a fresh output directory for every capture. Mode 0 produces the
byte-identical overscan-only control. Extract `evidence/runs.tar.gz` into a
fresh directory and pass it to `summarize_event.py` to reproduce the wall
coordinate comparisons. The paired standard test uses the edge-specific
`8/*-standard` reference images inside the parent overscan fix's `run-8.tar.gz`.

The staged ROM data uses the original key stencil and live P0/SM rows.
Mode 6 tests stable PF and varying KeyY. Modes 7 and 8 test actual map
transitions with two or one write. Mode 9 enables M0 in stable PF. Mode 10
combines the two-write transition and M0. Mode 11 selects between X85
and X88 before the event and dispatches via JMP indirect. The selector
lives in the same RIOT locations that held the SM read pointer prior to
the completed copy. The constrained event uses the existing game queue
and bank 1's post-logic address space. No writable code is used.

These modes deliberately retain their separate evidence domains. A
successful fixture in one mode gives no coverage of the other modes in
that ROM. The V02 release criteria and G5 remain open.
