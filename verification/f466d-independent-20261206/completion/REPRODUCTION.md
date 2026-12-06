# LET ME OUT! — VERIFICATION II F4.6.6 D — completion evidence

Date: 2026-12-06. Disposition: VERIFICATION_PASS_WITH_LIMITATIONS, **only** bounded emulator-based technical verification. No release or hardware/human tests. Full report: `results/COMPLETION_REPORT_TO_MAIN_XV.md`.

This ZIP includes the exact unchanged 16,384-byte NTSC F6 ROM at `rom/let-me-out.bin` (SHA256 `c0e7e27c2ed8aacceac49d2e88a695027afb6ee0483f5e64ea76f31cfdf6a3b9`), qualified frozen Gopher v0.57.2 stock binary `evidence/qualify/gopher-stock` (SHA256 `801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da`), frozen native source under `src/tree/`, and checked DASM listings/symbols/bank images under `evidence/qualify/native1/`.  Sources derive from official pinned archive/native commit; the assembly is **not modified**. Package test scripts have ONLY relative path substitutions for portability; compare them with logged original run scripts if necessary.

The companion prior partial archive (not duplicated here) is https://drive.google.com/file/d/1wcElHgt7ML3wMn45ekBOn9jYFQxZpdyi/view (SHA256 `ae51d08886c9baa7f534a0650e9997c66aacc01f7347ae584df12d4a4f21025d`) and contains 264,000 raw frames, 23 CI artifacts, 116+8 directed and clean cold controls, two Stellas, four native ROM builds, media audit. MAIN independently deduplicated the old campaign to 185,150 distinct active frames.

## Reproduction on a qualified Linux environment

Use the official approved ATARI2600 TOOLCHAIN from https://drive.google.com/drive/folders/1Kk5e-WePyS9Abz8On0nRBGpcWVuBvh4F and its common `atari2600-x11-bootstrap.sh` as necessary; require **real SMOKE_PASS**. The project-specific v0.57.2 stock Gopher is separately pinned in this archive. Stock binary must be executable (`chmod +x evidence/qualify/gopher-stock`). Python3, Pillow, native Gopher dynamic dependencies required; no fresh toolchain reinstallation if already available. Run from package root. The script's stock emulator and original source locations are relative to the script root; do not write into frozen product source.

Examples (each writes to `results` and can replace same-named result files, so copy the package if preserving originals):

```bash
sha256sum -c SHA256SUMS
python3 tests/independent_timing_closure.py --mode directed --out results/timing-directed-rerun.json
python3 tests/independent_timing_closure.py --mode review --out results/timing-review-rerun.json
python3 tests/independent_timing_closure.py --mode extra --out results/timing-extra-rerun.json
python3 tests/independent_timing_closure.py --mode 181 --out results/timing-181-rerun.json
python3 tests/independent_timing_closure.py --mode stages --out results/timing-stages-rerun.json
python3 tests/independent_intim16_real.py
python3 tests/independent_stack_cfg.py
python3 tests/independent_keydrop.py
python3 tests/independent_shot_priority.py
python3 tests/independent_random_forms.py
python3 tests/independent_tiers.py
python3 tests/independent_pixels.py
python3 tests/independent_masks_correct.py
python3 tests/independent_audio.py
python3 tests/independent_alarm.py
# Natural progression is deliberately bounded, not a bulk stress campaign:
START_DELAY=24 python3 tests/independent_progression.py
```

Some scripts use `RESULTS_DIR` or hardcoded result names; the included recorded JSON/PNG/log evidence is immutable if archive remains read-only. Source fixture provenance files are also included under `evidence/LET-ME-OUT-F466-D-FINAL-READBACK/rerun/`. A natural test re-run may differ in random start phase. Synthetic RAM/CPU-A initialization is tagged in each script; don't reclassify as clean cold gameplay.

## Independent evidence structure

`tests/` test source + fixtures including failed-method examples; `results/` verified new raw JSON, logs, 24 game screenshots, 192 sprite screenshots, smoke evidence, negative method logs and consolidated report; `src/tree/` frozen original; `rom/` frozen official ROM; `evidence/qualify/` qualified stock Gopher and frozen native listings; `evidence/LET-ME.../rerun/` previous specialist's **input stimulus only**.

Exact current authority: four androids, 20/30/40 chase, 45 per survivor at physical exit, first extra life500 then every1000. Historical five-actor/old reward rules are not current F46 experiment oracle. All conclusion and limitations in report; user/product final approval remains blocked and G5 formal gate open.
