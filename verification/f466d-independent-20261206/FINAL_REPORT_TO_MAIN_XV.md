# LET ME OUT! F4.6.6 D — VERIFICATION II — Independent final product verification

**Report date:** 2026-12-06. **Disposition: VERIFICATION_PARTIAL.**

This is a new independent test campaign against the **unchanged** frozen F4.6.6 D product. It is not a PR, developer sign-off, production merge, release approval, or a formal gate closure. The independent verification role is distinct from previous specialists, although this chat history once contained unrelated old V02 development; the present tests use newly written observers and do not count that old development as verification.

## 1. Identity, authority, protected production

- MAIN XV order: [Issue #31 comment 7462780610](https://github.com/Odourman/let-me-out/issues/31#issuecomment-7462780610).
- Exact production commit: `80dcab4d0767a4c648dee20998db0fd9e0290d3c`; native build source commit: `8d36cd4ecfaba3066f1e1d92be0ec021758bb6ce`.
- Exact official ROM from [Google Drive](https://drive.google.com/file/d/1B_hnNOecl_lJJAlWb9bKUN8BgaGguZH-/view): 16,384-byte NTSC F6, SHA-256 `c0e7e27c2ed8aacceac49d2e88a695027afb6ee0483f5e64ea76f31cfdf6a3b9`.
- Original [native build ZIP](https://drive.google.com/file/d/1q2qejUXSDkdTwCx8RfoXDu-8CXDX5S9r/view), SHA-256 `66d87b6a7167a296dbe00de447595e21bb5f3eef5de03a7fd375ec6c9388fc66`.
- `compare_commits` showed that native commit is exactly one commit ahead of production and changes **only** workflows/tests/witness data, no `rom/fullgame/` files. Verification branch started at native commit and added **only** verification scripts/CI/documentation.
- Current authorized F46 experiment: **four** androids, hunt cadence 20/30/40, 45 per survivor on committed exit, first extra life at 500 then 1,000 intervals. Older five/six-actor original/Master Spec entries and differently priced score systems are historical, not automatically criteria for this F46 trial. The trial's success is not a unilateral user design waiver or final formal product acceptance. REWARD/LATE36/COMBINED not incorporated.

## 2. Two independent native builds, full-bank identity, toolchain qualification — PASS

Two isolated unpacked copies of the frozen source archive independently assembled with official native DASM 2.20.14.1 and **exact** F466=3 build flags. Both ROMs byte-for-byte match official SHA above and their four 4,096-byte banks match the native archive. A further two fresh isolated native source builds in independent CI also passed, independently matching all bank binaries.

Bank identities:
```text
f835d66bb5883e0aba47da9cbb456b9ff197f42eb60e8540f62397b1b507ee9c  logic.bank
223d13e4c3d12a4f6612c697a73806fdf10785af6b1dfcd0a3bed3e18c5661ad  map-service.bank
8ffd59ab9953b32cb590abbc149c1338a9c32c8f49d118e5769a00e5a17dfe94  room-video.bank
bac9d62f2c4465390103fca1ece01b8d0b5b94734685cc0ef2019189be2f8e6a  video.bank
```

[Official shared ATARI2600 TOOLCHAIN](https://drive.google.com/drive/folders/1Kk5e-WePyS9Abz8On0nRBGpcWVuBvh4F) verified against internal SHA manifest. The common X11 helper performed **actual SMOKE_PASS**, including native DASM, Gopher and real Stella X11 imagery. This package's bundled Gopher is *v0.55*, so it was **not substituted** for requested v0.57.2 gameplay tests.

## 3. New independent Gopher2600 v0.57.2 campaigns — PASS for checked invariants

[Actions run 47691974754](https://github.com/Odourman/let-me-out/actions/runs/47691974754) completed **23/23 jobs SUCCESS** (one qualification and 22 natural streams). Pin the official unmodified stock release binary SHA `801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da`. New Go observer compiled against public v0.57.2 emulator source, no game/ROM/RAM injection. A second test runs stock HEADLESS against the same physical controller inputs: **three profiles × 240 frames = 720 frames with zero raster/public-RIOT parity differences, 39 public RAM fields per frame**. Deliberately corrupting one ROM byte is rejected, as required.

Twenty-two new independent 12,000-frame sessions, 11 profiles and two held-out seeds `99119081`/`99119082`: **264,000 recorded frames, 252,702 actual active gameplay frames**, 0 observed non-262 **regular** raster anomalies, 0 observer-reported errors, all four maps observed. Precisely 263,978/264,000 recorded frames were 262 lines, while each of the 22 cold-start sessions began with one 35-line initialization frame; these startup frames were excluded from active gameplay claims. Raw archived frame streams were downloaded, ZIP-CRC-checked, read independently for every frame, with 22 clean audit reports. **16 unique total input hashes** among 22 runs; 6 runs replay duplicate deterministic inputs and must not be presented as unique input coverage.

Observed natural events: **6,847 shot spawns, 363 life losses, 21 key pickups and 3 committed exits**. Map active-frame counts: R0 80,571; R1 53,299; R2 44,299; R3 74,533. The 21 pickups and 3 exits are genuine non-POKE natural emulator outcomes. Natural runs did **not** establish sustained high-tier survival, extra-life gameplay or high-score acquisition: no nonzero points observed. It is not legitimate to infer human balance from agents.

Real Go observer checks every frame for screen scanline totals, controller port pins, legal state, stateful room/carry, stack minimum, neutral-fire shooter invalidity, CPU jam and bank selection. All four banks were directly assembled and byte-compared; all four banks had recorded execution in every run: bank0 784,705,574, bank1 191,334,618, bank2 112,801,308, bank3 330,167,389 instruction-observer hits, with 2,371,250 recorded bank transitions. Runtime stage/cache high-bit categories were 0:252,519; 1:109; 2:51; 3:2 sampled hits. This is coverage evidence, **not** an exhaustive bank or maximum-cycle proof.

In the 22 streams, minimum observed stack pointer **SP=$F9 (6 observed stack bytes)**, natural measured smallest WaitBlank observation **205 cycles** (not universal worst-case), natural overscan observation **181 cycles** (1 cycle below previous HEALTH report's 182 observation; investigate measurement reference/coverage before declaring a bound), FrameTail **22 cycles**. These are sample observations and cannot replace static/liveness/bank-switch proof or a maximum-76-cycle universal TIA theorem. Source-level conservative stack cap 8 bytes is a reviewed HEALTH claim, not a fully independent proof here.

## 4. New directed game mechanics — PASS for observed fixtures, not a universal proof

On locally independently SHA-qualified **stock Gopher v0.57.2**, ran **116/116 targeted fixture tests PASS**, 1,022 real emulator frames, with test initialization via explicitly logged synthetic POKE states, then normal STICK/STEP FRAME progression. Includes:

- All **8 shooting directions in each of four maps** (32 fixture cases), neutral-FIRE does not spawn a shot, original direction codes and first projectile fire, and immediate physical movement after FIRE release.
- Four locked TOP/BOTTOM outer doors stop physical passage for 12 sampled frames each.
- **80 seeded physical-unlock-and-exit score cases**, every map, 0/1/2/3 surviving androids × initial scores 0, 490, 1490, 2490, 65500. Observed `+45×survivors`, 500/1500/2500 extra-life threshold crossings and score cap 65535 correctly applied in all cases. Correct passage requires the actual directional joystick sequence even though the held-key initial state is synthetically prepared.

A separate **8/8 true controller-only cold starts** (no POKE at all) also PASS: all eight directional shots/neutral FIRE/immediate movement. This pure cold-start subcampaign covered room 1, not all four rooms; all-map eight-direction tests above are seeded fixtures. All 116 fixture cases are not equivalent to 116 human gameplay achievements.

**Negative harness control:** Initial local attempts at 32 direction-release cases failed due to Gopher's toggle semantics for repeated `STICK LEFT RIGHT` etc. Independent reproduction showed sending an already pressed cardinal command **toggles it OFF**, leaving SWCHA neutral. Corrected fixture inputs release all four cardinal directions before re-pressing the requested direction; the same cases passed 116/116. Original invalid negative results are preserved and explicitly not classified as game defects.

## 5. Two independently replayed critical raster negatives — PASS for W012/W013 only

Using own recorded Stella debugger scripts and source-exact W012/W013 120-byte initial states, two authentic emulator builds and an actual older B-ROM negative:

| Fixture | D / Stella 6.7.1 | D / Stella 7.0 | Old B / Stella 6.7.1 | Old B / Stella 7.0 |
|---|---:|---:|---:|---:|
| W012, held LEFT+UP | 262 | 262 | 263 | 263 |
| W013, held LEFT+UP | 262 | 262 | 263 | 263 |

Old B **neutral** control: 262 for both W012 and W013 in Stella 7.0. SHA-256 of Stella 7.0 binary `91929226dd62fbd2abc7cac85d188498663118ac4c8680a5dbd7b7b87979b329`; predecessor B ROM `04520f9f828b85b61349143b61891821e6cf00db77612d49080914154831abfb`. Raw debugger transcripts, full initial 120-byte fixtures, source-exact W012/W013 hashes and both runner scripts preserved in verifier's local evidence archive.

W001-W011, the other four hot cases, R466-17-3 and P7-near-399 are reviewed from previously produced specialist evidence but **were not all independently replayed**. These must remain NOT_RUN for this independent campaign, not inherited PASS.

## 6. AV inspection — sampled original, reused 5-minute authentic-media source

Directly fetched existing exact-D [PACH VII 5-minute gameplay/TIA audio media](https://drive.google.com/file/d/1mfuVPsh2y_hVuZsknZDp4CV2FrY1z4Jh/view); SHA-256 `db5997b2ac6ed39bd4b8434814d90e1af2b654e4baa80ded959884bada513d39`. Independent FFprobe: **300.373 s, 640×480 H.264, ~59.94fps video + mono 32kHz AAC**. A complete FFmpeg decode succeeded with zero stderr. Independently decoded PCM: 9,612,288 samples, overall RMS ~0.0597, 298 whole seconds above RMS0.001, 2 seconds near silence, **0 exact fullscale clipped samples**. Sampled actual scenes over the full five minutes: HUD and multiple brown-map interiors visible; this is NOT a frame-by-frame original-mask/TIA verification and does not independently establish TIA capture provenance. The source PACH report claims genuine TIA; its origin is distinguished from new verifier tests. Reused the exact frozen ROM's pre-existing video rather than falsely claiming a newly rendered 5-minute video.

## 7. Explicit unverified acceptance areas

**NOT_RUN / INCONCLUSIVE as independent final acceptance**:
- Complete special W001-W011 witness matrix, four more hot states, R466-17-3, P7-near-399; only W012/W013 re-run independently in both Stellas.
- Formal proof of every program path's **76 CPU-cycle raster bound**, global 262 scanline result, 59/182/22/8 CPU reserves, complete F6 bank-switch/control-flow/hardware stack write bound. Natural samples and developer HEALTH CFG cannot be promoted into universal proofs.
- Full independent exact-8×9 mask pixel oracle, all simultaneous objects, worst flicker/occlusion, screen bottom and alternate video-bank image parity; only human-visible still sampling and preserved specialist evidence reviewed.
- Exhaustive enemy AI/tier transition speeds 20/30/40 and fair carrier distribution, full level progression and stochastic human pacing. All four maps had real active frames; the four source-defined shapes and specialist reference pixels were reviewed but NOT independently checked by a complete pixel oracle.
- Every physical shot-hit priority, natural key-drop coordinate and all death animations, combined rare events, game-over reset and high-score/restart mechanics. User-facing 8-way controls and score/exit are directly exercised, but edge-case exhaustive tests incomplete.
- Independent raw TIA sound register event-priority and post-effect music-return timing; prior HEALTH and PACH evidence exists but reused.
- Physical original Atari hardware tests and real human difficulty/playability testing.

## 8. Formal outcome and publication

**VERIFICATION_PARTIAL.** Strong independent identification, reproducible builds, very large dynamic sample, specific W012/W013 fixed negatives and multiple user-facing controls/gameplay fixture passes. **No confirmed new product-blocking ROM regression has been identified in these executed cases**, but evidence does not justify full product verification PASS or PASS_WITH_LIMITATIONS, primarily due incomplete critical witness and audiovisual/event-priority coverage and no human/hardware test. Product code and all original checkpoints remain untouched.

Independent source: `verification/f466d-independent-20261206/` in separate branch, plus workflow `.github/workflows/f466-independent-verification.yml`. Raw CI results at [run 47691974754](https://github.com/Odourman/let-me-out/actions/runs/47691974754). Independent local evidence ZIP contains directed/Stella/AV/source/build audits. No merge, mapper/PAL change, balancing, release or formal gate close.
