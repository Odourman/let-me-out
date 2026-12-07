# LET ME OUT! – ROM DEVELOPMENT XII → MAIN XVII
## Packed3 isolated native experiment – RETAIN_C9
Date 2026-12-07. Evidence grade: DEVELOPER_OBSERVED (not independent verification). No promotion, merge, release, or new gameplay scope.

Authority: https://github.com/Odourman/let-me-out/issues/31#issuecomment-7495583939. Native start c13826fd58d47c81157278797adbc2fb84f55002; production bf1d47be3999d42e01ebbde30ac7f94f8a42b988. Isolated branch experiment/c9-packed3-visibility-20261207. Exact tested source commit 66c760b7e294de1f1e5ed1fdafae8e0bc742df23. All ten source blob hashes checked against the locally tested files. C9 is retained unchanged, SHA256 e9cfc8f6951a71997d87efdeefa4156044d6494c53d53105ca3c0f20b14899c2.

### Work performed
Read current authority, AGENTS, original Master Spec and decisions (later C9 decisions supersede older counts and scoring), frozen native source, independent verification, F4.8 negatives, AI XI negatives, 30 Atari tricks and holistic model evidence. Targeted reuse: multiplexing, NUSIZ, packed bitplanes, lookup tables, bank fragmentation, RAM lifetime, static stack CFG, source listing accounting and prior exact native RGB corpus. Not an exhaustive new audit of every other Atari project.

Official shared V1 toolchain archive SHA256 b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b and X11 helper 9f9ea24ba4455e2def84802a656775fabded7c90c19975fad296593804427c37. Actual fresh SMOKE_PASS using approved helper, including kit DASM/Gopher/Stella smoke. Separate pinned stock Gopher v0.57.2 rev 2af86eb725739adbf3d9d45cea2ed69eea57da2a SHA256 801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da recovered using Actions run 47931569125. F6 and numerical controller pins qualified. Two separate clean native control builds and final experiment flag 0 are byte-identical to C9. Final source rebuilt all five variants, exact binary reproduction. Full model rerun (24 phase sweeps and both witness histories) equals archived scheduler_results.json byte-for-byte; offline P1 model is not native raster evidence.

### Four native variants
D3Plan/FPair/D3Assist execute baseline before saving LastDrawn. Post-plan optional substitution operates only on the first white P1 slot, preserving baseline shadow and protected key/death allocations, excludes assisted/multi-copy layouts, with TIMINT/INTIM guard. Age fields are saturating bitplanes in $C7 (QueueLo+5); variant D uses $CE for service rotor. Scratch reused after baseline planning. Age is based on selected mask, not a proof of complete physical visibility; gate skip can freeze counters. A same-Y singleton; B same setup/no later end; C broader first-slot compatibility, never displace overdue baseline anchor; D broader compatibility with service-based rotor. This is a reduced native policy, NOT the full offline subset scheduler. Initial reset in map service shifted bank 2; replaced by bank 1 wrapper, restoring other banks byte-for-byte. Early builds and failed layout logs retained.

| Variant | SHA256 | Bank diff [0,1,2,3] | Bank1 ORG gap | Static stack |
|---|---|---|---:|---:|
| C9 / 0 | e9cfc8f6951a71997d87efdeefa4156044d6494c53d53105ca3c0f20b14899c2 | 0,0,0,0 | 693 | 8 |
| A / 1 | 21aad34e8cf5d750506e38788840c0997b0a6cc65c7a5aa06c3395426f1c3657 | 0,363,0,0 | 410 | 8 |
| B / 2 | c03a6d856a43a5453406e36211bbd6cc1dff58a8230e72eb5bcec95ab6d30a5d | 0,368,0,0 | 405 | 8 |
| C / 3 | 4a8baab496d9801641a48d8beac003ec837b99e5e9c35a7a4243dc4e3d617520 | 0,377,0,0 | 396 | 8 |
| D / 4 | 50d407cf2ad08ccb8498f64fab7a74dbff58e0bd018a69911eefc51e64e35b19 | 0,387,0,0 | 386 | 8 |

All 16384 bytes; ORG gaps are measured address allocations, not guaranteed free resources. Bank2 gaps 105, other banks 190 each unchanged. Static stack analysis overapproximates branches, assumes valid queue/index values; max 8 bytes, min SP $F7, no CFG errors. No new RAM outside RIOT; no exhaustive dynamic lifetime, stack or collision qualification. Added start overhead, optional path consumes VBLANK budget; no blanket cycle-exact claim. No project-specific patched emulator used.

### Actual Gopher raster results
Each of C9 and four variants ran 720 dense edge + 768 broad + 288 death + 418 witness frames (58 controller-history replay and 360 synthetic phase sweeps), 2194 frames each, all 262, total 10970. Directed POKE fixtures are synthetic, NOT natural play. 58 consecutive-history replay frames use real controller pins with initial state injection; not cold-start longplay. Baseline 1776/1776 archived graphics reference RGB exact; all 58 original real-history RGB exact across all variants. Extra 12-frame death-one per C9/A/B passed exact RGB. C witness reset correction repeated 418 frames, same outcome; both logs preserved. All paired comparisons are recorded in COMPARISON.json; 4 x 2194 = 8776 paired frames, zero protected color/HUD hash changes and zero shadow history differences in this corpus. Protected measurements are actual coordinates/hashes for yellow, brown, gold, red and HUD, not an exhaustive gameplay proof.

| Metric | C9 | A | B | C | D |
|---|---:|---:|---:|---:|---:|
| Dense max absence (frames) | 11 | 11 | 11 | 11 | 11 |
| Dense max per ID | 8/11/11/3 | 11/5/11/3 | 11/5/11/3 | 8/11/11/3 | 8/11/11/3 |
| Dense near absent (Chebyshev <=16) | 364 | 380 | 380 | 364 | 364 |
| Dense absent / full | 1120/320 | 1120/320 | 1120/320 | 1120/320 | 1120/320 |
| Broad max absence | 4 | 4 | 4 | 3 | 3 |
| Broad max per ID | 2/2/2/4 | 2/2/2/4 | 2/2/2/4 | 2/2/3/3 | 2/2/3/3 |
| Witness including phase sweeps max | 11 | 11 | 11 | 11 | 11 |
| RGB differences dense/broad/death/witness | 0 | 16/0/0/15 | 16/0/0/15 | 0/1/0/0 | 0/1/0/0 |

A/B trade fairness between identities and increase near absent 16 (4.4%); C/D shift one broad frame but not dense or witness worst case. No sufficient gain. In the 58 actual-history frames all variants give exact C9 RGB. Model target 12→5 and near absence reduction >=23.3% not achieved; comparing native corpus 11 to model 12 directly would conflate inputs and render abstractions.

### Timing / critical blocker
Four prior XI VBLANK-failure state fixtures 672/677/685/886: all four + C9 4/4 262, no expired VBLANK. 12 critical C9 drop predecessors with two contiguous frames each: all 24/24 262 per build, measured minimum overscan +20, FrameTail +9 CPU cycles unchanged. BUT all four Packed3 variants differ in NDir+4 pre-shot cache 8/24 frames (4 complete→partial, 4 partial→cold); see F466PreShot and F466UsePath. Thus no claim that cache states or total overscan computation are preserved. No new observed raster overflow in tested pilot; cache regression is real, not a demonstrated game-state/shot miss. Gate harness initial C/D invocation used wrong fixture mode (KeyError buttons); zero frames counted, retained and corrected sequence rerun 4/4. The restricted post-plan substitution does not materially solve starvation and additional VBLANK work damages the cache budget. Full subset scheduling would need a different planner and further optimization; not established as impossible by these four tests.

### Stop
No viable improved candidate, so stop RETAIN_C9. Full W001–W013/broad39/120-drop/462-case timing matrix, full new Stella comparisons, dynamic complete stack/RAM, shot/audio/gameplay equivalence, real controller-only longplay and new TIA-audio video were not run for rejected variants. No assertion of full compliance or physical hardware validity. C9 retains prior independent PASS WITH LIMITATIONS; this is not a new verification or product acceptance. Recommend no additional scheduler work without a concrete new technical hypothesis and approval; preserve frozen C9 and remaining user playtest gate. Reproducible evidence includes binaries, listings, maps/symbols, raw RGB-derived measurements, selected screenshots, timing records, build commands, exact source and fixture inputs, failed attempts, smoke and model output. See REPRODUCE.md and SHA256SUMS.txt.
