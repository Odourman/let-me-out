# LET ME OUT! | VERIFICATION III | OPT2 INDEPENDENT DELTA | 2026-12-17

**INDEPENDENT_TARGETED_OPT2_DELTA_PASS_WITH_LIMITATIONS / CONDITIONAL_TIMING_GAIN_REPRODUCED / SOURCE_AND_ROM_IDENTITY_PASS / NATIVE_SAMPLE_EQUIVALENCE_PASS / ASYNC_AND_NEAR_VISIBILITY_LIMITATIONS_RETAINED / HARDWARE_NOT_RUN / FREEZE_B10_48 / FREEZE_OPT2 / RETAIN_1_0 / NO_PROMOTION / NO_IMPLEMENTATION.**

## Authority, identities and scope

Binding MAIN instruction: Issue #31 comment 7790564567 (2026-12-17). Developer handoff: comment 7777143788. Read current authority queue, AGENTS.md and independently closed B10-48 report at `263c1aaf011d1fc6812f616e74d49bbe193bf659`. This is a separate, read-only qualification. No source/ROM repairs, product changes, merged code, tags or releases were performed.

| Item | Frozen B10-48 | Frozen OPT2 |
|---|---|---|
| Source SHA | `cd0278402117c9a77f444e27cd68bc5ceb92b5c7` | `888ffe1d5e9f2c8b91b254107c11ab7c5c020f0c` |
| ROM SHA256 | `6ece4054658355fc284a2865f37f00087a9620736d1ca53464b15b6bb7027e2e` | `51e0ea51c10923f06ed0091e6c1a217fb5c3fe4fe1829eee6fd6a32a22dd65cf` |
| Physical binary | 16384B F6 NTSC | 16384B F6 NTSC |

GitHub native compare confirms OPT2 is exactly four commits ahead, with **four** changed paths: `rom/fullgame/{emergency_dual.inc,f_ai.inc,game.asm,health_collision.inc}`. Git blob hashes of all four OPT2 source files from the developer ZIP and independent local snapshot match the GitHub connector readback. The other source paths are unchanged. GitHub head remains the frozen exact OPT2 commit. Independently downloaded both ROMs from Drive, rehashed both, and compared each **byte for byte** with independently rebuilt output: PASS. Bank offset differences `[0,0,210,0]`. Bank2's 210 differing ROM bytes include address relocation; they are not 210 new instruction bytes. The other three banks are byte identical.

Original developer evidence ZIP 3,543,980B SHA256 `819b1ddd5daf17f46939bcc141eebbc5c9ffa94b73b4492fe71fb82277e1e86d`: independent ZIP CRC PASS; all **1159/1159 SHA256SUMS entries** independently rehashed. This establishes integrity of the received developer archive, **not** independent validity of its claimed tests.

## Environment and independent builds

Approved shared official toolchain ZIP SHA256 `b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b` independently fetched and verified. Official host-only X11 helper SHA256 `9f9ea24ba4455e2def84802a656775fabded7c90c19975fad296593804427c37`, used after first attempted unwrapped bootstrap failed due to broken X11 ImageMagick capture. New official smoke run ended in **actual SMOKE_PASS**, with two emulator regression passes. No changes were made to approved kit or system alternatives. Independent exact builds of the reconstructed B10-48 and OPT2 source snapshots, using the documented `build-opt.sh` flags and approved DASM, produced the exact above hashes. Source files were restored to OPT2 afterward. Old original negatives and previous B10-48 closure remain preserved.

Native selected controls used the separately qualified unmodified **stock Gopher2600 v0.57.2** (`2af86eb725739adbf3d9d45cea2ed69eea57da2a`, executable SHA256 `801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da`) and F6 mapper. Source/debugger fixture injection is always classified as **SYNTHETIC_PAIRED_NATIVE**, not natural game incidence. Controller-only replays from cold reset and sound capture are separate. No original NTSC Atari hardware was tested.

## Opcode, flags, bounds and static resources

The four precise changes were reviewed against the assembled `.lst`/`.sym` and executable bank2 bytes:

1. `emergency_dual.inc`: admitted `CMP DualFullMin,y` establishes `C=1`; `LDA NX,x` preserves flags; new `ADC #6` equals old `CLC; ADC #7` at ordinary binary valid-state input. The original reject branch is preserved. Admitted paths save two executed cycles.
2. `f_ai.inc`: taken `BCC BZAbove` after `CMP Tmp` establishes `C=0`. On the EMERGENCY branch, `NY+8` with altered strict comparisons replaces `NY+9`, preserving equality handling under legal nonwrapping anchors. An independent finite test against *assembled* SetupTable values covered **57,380** combinations with no class mismatch. Out-of-domain RAM corruption and all register/decimal-state paths are not universally proven.
3. `health_collision.inc`: `B10Hunt` preserves normal branches, moves `INY` solely into the 5..7 stage and returns `A=3` directly for the eligible early rare case whose entry `Y=2`. It changes neither schedule constants nor intended fifth-stage ceiling.
4. `game.asm`: with admitted `A=1..4`, two `ASL`s leave `C=0`; `SBC #3` computes `4*(A-1)` because the borrow subtracts one extra. This requires normal binary `D=0` when the path is taken. Subsequent consumer resets C as documented. A nonstandard decimal-mode entry would invalidate this claim; no full all-state D-flag proof was attempted.

Assembled instruction CFG inventory was **recomputed on the independent builds**, not merely copied: 8229 → **8221 bytes**, 4078 → 4072 instruction starts, 6312 → 6305 conservative reached states. Fragmented bank-local savings do **not** reduce the physical 16KiB ROM and do not release an identified RAM byte. Static modeled call/stack maximum is six bytes (minimum SP `$F9`) both variants; no new persistent RAM layout or stack call edges; sampled native breakpoint minimum SP `$FB`. This is a bounded model, not an exhaustive phase-specific RAM liveness theorem.

Recomputed **all twelve** conditional RIOT/timing classes directly from independently built instruction listing and model script, including possible branch page-crossing costs, F6 dispatch, all 76 renderer start phases and conservative suffix. In qualifying valid-state envelopes:

| Metric | B10-48 | OPT2 | Delta |
|---|---:|---:|---:|
| Late timer minimum modeled reserve | 7 | 9 | +2 cycles |
| Late reserve with extra timer-read debit | 6 | 8 | +2 cycles |
| Early-reject minimum modeled reserve | 25 | 31 | +6 cycles |
| Early-to-late maximum bounded path | 450 | 444 | -6 cycles |
| Compiled instruction bytes | 8229 | 8221 | -8 bytes |
| Physical ROM bytes | 16384 | 16384 | unchanged |
| Conservative stack maximum | 6 | 6 | unchanged |

These are **conditional timer models**, not universal silicon worst-case execution time or unconditional +2/+6 per frame. Some paths take the unchanged partial class; no increased budget threshold/credit was introduced. Branch page crossings are calculated in the inspected model, but there was no new exhaustive per-visible-scanline instrumented timing campaign. Known B10-48 independent closure is reused within its proven limits.

## Fresh independent native evidence

**154 exact paired one-frame fixtures, 308 independently executed F6 frames.** These replay 66 previous budget cases, 64 stable speed cases covering four rooms and stage/speed boundaries, and 24 input rise/fall edges. Rechecked actual opcode and controller pins in stock debugger. All **154/154** pairs have identical full 128-byte post-frame RAM, native RGB SHA256, planned and actual stride, individual visibility classification; all regular **262** scanlines, no sampled timer expiry or flagged stack/raster fault. Native WaitBlank remaining cycles shifted by **+76 in 10/154**, unchanged in 144; this is one scanline of alignment/waiting slack and emphatically **not** 76 fewer instructions. Overscan remaining cycles were **+2 in 93**, **+4 in 25**, unchanged in 36. Measured fixture minimum WaitBlank control 117, OPT2 122; overscan minimum 807 and 809. Neither fixture minimum is an all-path WCET.

**Cold controller-only replay:** new **240 frames per ROM**, no POKEs, 240/240 full 128-byte post-frame RAM and actual input pins identical, all **15/15** selected native RGB screen hashes identical. Each ROM yielded 239 regular 262-line frames and one 35-line startup, rooms A/B observed. This is a new bounded independent replay, not four-room longplay or all event sequences.

**Near/flicker/async negative control:** fresh native OPT2 **32 × 5 = 160** frames from adversarial injected historical near-witness states compared against previously independent B10-48 raw records. **160/160** full post-RAM and classified visibility states match, all 262 lines, no reported new fault; original **32/32** deliberate asynchronous preplan edge mismatches still occur. Across the strongly selected 160 near exposures, 88 absent and 72 full; the historical maximum of **two** consecutive near-absence frames remains. These are not random-play probabilities, a waiver or a visibility improvement. B10-48's retained async mismatch and flicker are *not fixed* by OPT2.

**Independent audio:** two fresh stock Gopher 240-frame controller playback runs, host capture shim (no patched ROM), ended `exit=0` and created equal binary 16-bit mono 31,360Hz WAVs, **125,274 samples**, each SHA256 `29e74630348ef695f029516a43c3c46d0a39e9260880b99a8f9ba70bdc17e991`. This is observed PCM identity only for the selected playback; no universal sound-path equivalence.

Finite speed/stride source and native checks in the specified 10/25/30/38/48 schedule, max actor stride 4, planned/actual movement and peer walls show no changed outcome in selected cases; checks of score, shooting, pickup, death, exit, audiovisual output and all game scenes are **bounded by the listed replays**. There is no new long end-to-end four-room completed gameplay run, no universal map-pixel/per-scanline verification and no exhaustive CPU decimal/stack/RAM liveness proof. The claim that *all possible game states* are behaviorally identical is not established.

## Disposition for MAIN

**PASS WITH LIMITATIONS** for the narrow optimized delta: exact ROM reproducibility, four-file changed-source control, measured instruction footprint saving and modeled conditional +2/+6 late/early gains are supported; fresh native evidence found no regression in selected gameplay, raster, RAM, input, visibility or audio observations. The gain is technically genuine but **small**; the physical ROM remains 16KiB, and no RAM saving/flicker reduction has been shown. Recommend MAIN **consider OPT2 as the technically preferred test-only replacement candidate for B10-48** *only* after receiving this independent report and explicitly deciding whether the modest optimization is worth another candidate acceptance step. There is **no authorization to promote**, no unconditional release PASS, and no claim that emulator tests substitute for actual Atari hardware.

**STOP: FREEZE_B10_48 / FREEZE_OPT2 / RETAIN_1_0 / NO_PROMOTION / NO_IMPLEMENTATION.** Official RC2 1.0 remains product. Do not edit, tag, merge, package, replace or publish a product release on the basis of this report. Prior async/flicker negatives and evidence remain retained.

## Reproduction

`INDEPENDENT_AUDIT.py` checks evidence integrity/behavior comparisons directly from fresh native logs after unpacking this ZIP: `python3 INDEPENDENT_AUDIT.py`. It does **not** rerun the emulator. `source-snapshots/`, fresh ROMs, the approved build script, fresh build logs and complete fixed test inputs support independent rebuilds using exactly the qualified shared toolchain and separate stock Gopher. See `REPRODUCE.md`. The ZIP includes all new post-processor inputs and selected screenshots/PCM. Prior B10-48 verified closure, developer OPT2 ZIP and original negative archives remain externally referenced with their immutable hashes; they are not silently relabeled as this fresh independent run.


## Independently published evidence (readback)

- [Independent ZIP on Google Drive](https://drive.google.com/file/d/1aKv_Bzb6L1jL_CcK-X8woq5-3r6lsxjv/view), SHA256 `8bd42ed26b88e934ba28bf0443a4c63c054df1a3e5ca5d28d48f021e97ad3d71`, 2,273,253 bytes, 845 independently hashed payload files, metadata rechecked after upload.
- [Plain-text report on Google Drive](https://drive.google.com/file/d/1wNZER6mtqo05q_7aEeTGQc2VLxWOwWf3/view).
- [Reproduction notes on Google Drive](https://drive.google.com/file/d/1oiYjeJMFpqt1W1Ghy8fOCxW7qAyAijhN/view).
