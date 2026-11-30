# ROM DEVELOPMENT V — renderer experiments, no promotion

Frozen four-room base: e3112e6b8b3d6a7778ff024be80a06cdd233c2de.
Authority: Issue #31, comments 7273688240 and 7275811456.
All flags are opt-in and mutually exclusive. Native DASM local rebuilds: all eight ROMs match their measured binaries byte for byte.

| Mode | TOP SHA-256 | BOTTOM SHA-256 |
| --- | --- | --- |
| baseline | ead9f1e353cf7ac1fff234db8fda6d2fccc5212b7d114b98ec7a8a498e2a5267 | 00e0eb806c683a56ba33a51ed70fa2c078a2a333e25ce8378a162b97fc3d14ba |
| --pf-skip-zero-hmove | 42471d1f19c8dfc9f51041dacda31a03ed7d8ab95649a0515870b313a2103c6f | 710b79d7e40220526cbe1518ba794d015338544cd29e8b4da06622c9dbb0d8a3 |
| --pf-late-hmove | e4172c07e67d886c5e7e7c7d6657331a94ffefb256451c63f653b8c1fd6e43c9 | fa424e8acb15bb24335930cc617bfa12e31876e0f3ff3964deef8438dc9fe402 |
| --pf-pair-copy | 220cb459fe11dc25f882f513b282b40f078b1b78f44da60a64d2f3f1db8e8c45 | 00a822b939db6826836991c201a2dcc32e89c98b8ba16277be47c10ae98b006d |

Build: cd rom/fullgame; python build.py --dasm /usr/bin/dasm --edge top --blink 8 --logic-bank2 --progression [optional flag]. Repeat bottom. All 16384 bytes.

DEVELOPER_OBSERVED: Pillow fix, Actions 46402462496 and 46402796917 completed SUCCESS (test execution, not graphics acceptance). Artifact 15370432730 contains actual Gopher traces; 1169 TOP and 1098 BOTTOM baseline/skip replay frames, zero counted deviations after warmup. 35 nonzero glyph samples each edge: NextRoom CL139 baseline, CL145 skip (+2 CPU cycles). Local directed zero sample same deadline.

Local Gopher v0.57.2 tests: baseline and skip cold joystick both edges A→D 210/390/570/750, 3 lives, 262 recorded. All room-entry fixture snapshots 20 missing brown / 0 extra; original same-Y B remains 2/5. Skip directed X78 recovers 4 wall pixels, but natural TOP key frames max extra white 7 (baseline 0); directed R2 up to 22 extra white vs baseline 8. NEGATIVE as general renderer.

Late path uses previous-line HMOVE c70, correction HMP0/HMM0 $80 and deferred HMCLR. Final zone X+3=75..81 only. Directed seven requested X72–78 each edge all 28/28 white, no extra white, zero missing left wall, 262 lines. Early clear and broader range were negative (wrong horizontal P1). No general room-entry wall gain; cold joystick both edges reaches 750/3 with measured 262. Natural key: TOP 32/48 visible, BOTTOM 24/48; max player missing 6/4; max NPC extra 0/3 (same as baseline). R2 POKE fixture still fails key and complete NPC ownership, active missile visible. BOUNDED_EXPERIMENT only, no promotion.

Pair path uses NUSIZ1 near copy for one identical form/same Y/exact 16-pixel gap and omits the search during floor key. All-M compatible same-Y fixture 3/5 vs 2/5 both edges. Original and other matching fixture remain 2/5. Natural joystick raster regressions (263 and severely truncated frames; pair replay timed out), NEGATIVE. Do not promote or combine flags.

Remaining: five complete dynamic masks, full R1/R2, universal PF repair, HUD/audio/presentation, global stack/cycles, A/V longplay, independent Verification. No design changes. G5_FORMAL_OPEN, INDEPENDENT_VERIFICATION=NOT_RUN.
