# LET ME OUT! — ROM DEVELOPMENT XIII → MAIN XVII
## Integrated Render Planner / IRP-6: DEVELOPER_PASS_WITH_LIMITATIONS

Date: 2026-12-08 (Stockholm). Bounded isolated technical campaign complete. Recommend IRP-6 for MAIN intake and subsequent separate independent delta verification. **C9 remains the frozen production and user-audition control. No promotion, merge, release, G5 closure or independent verdict.**

Authority: https://github.com/Odourman/let-me-out/issues/31#issuecomment-7498869360. Native start c13826fd58d47c81157278797adbc2fb84f55002; C9 production bf1d47be3999d42e01ebbde30ac7f94f8a42b988. Isolated branch experiment/c9-integrated-render-planner-20261207. Exact locally tested source f1483be7f91d77bbe8758bfe570f9a886fd13547; all 14 changed source Git blobs read back and matched local Git object hashes. Previous XII negatives preserved; no XII ROM used as base.

## Technical mechanism

Integrated D3Plan dispatch, not post-plan double work: decide the dropped-key phase before the original F41MissPriority scan, and omit the second live-priority scan when every candidate has already been pruned. Preserve key cadence, D3ReservePriority, D3SortNext, D3PlanFinish, FPair and D3AssistPlan, original geometry, actual visible kernels and game logic. IRP-6 restores exact original no-key-path CPU count; with key present but off-phase it selects ranks among only live IDs using small phase/count/rank tables, weights mixed near/far two-live case, and changes scheduling only where all live intervals coincide, all mask/gait codes differ, P0 cannot provide an additional slot, and no death animation is active. Otherwise fall back to original F41. No new persistent RAM in IRP-6. Scratch ownership before reserve/sort is reused; no new cartridge RAM. No AI, HUD, scoring, sound or mask change. IRP=0 defaults to exact C9. Final code contains six opt-in variants; feature-off and IRP-6 both reproduced in a separate clean source extraction. GitHub Actions also reproduced IRP-6 hash.

Mathematical research original 24 phase sweeps/two witness histories re-run byte-identical (scheduler_results SHA256 0485dcf9d60e122b0172aa759a2be2305a4fdd0cd6b7c6350cc966664ea8e200). New structural oracle enumerates P1 subsets (including reserved key/death), NUSIZ copy and P0 assist where allowed by geometry, optimistic timer gates: 418 witness frames, 184 actual complete living exposures vs 184 modeled maximum, no spare frame. This is a source-structural bound within the existing queue/kernel ABI, NOT universal proof of physical TIA optimality. For dense equal-Y distinct masks with P0 blocked and key consuming two out of three frames, one P1 white slot each third frame implies min maximum absence 3*n-1: two living 5, three 8. This motivates distributing physical capacity rather than adding post-processing. Previous Packed3 math was not a ROM result. IRP-6 is not complete Packed3 nor a global optimum across arbitrary layouts.

## Reproducible builds

| Variant | SHA256 | Bank diff [0,1,2,3] | Bank1 ORG gap bytes |
|---|---|---|---:|
| C9/0 | e9cfc8f6951a71997d87efdeefa4156044d6494c53d53105ca3c0f20b14899c2 | 0,0,0,0 | 693 |
| IRP1 | 12fc76b47bdeeeadcd1b35ca53b9467e3b21f10daf351d71830f3c600ce0f190 | 0,75,0,0 | 667 |
| IRP2 | 5c08f76d17515e7b430cbfb0a56d50b6d493d1907802bf8e5546cfa6a6314c3e | 0,166,0,0 | 592 |
| IRP3 | 17a96d69711357a41123093a1141082d26c011a4f47fe8a02d62f514fa248810 | 0,332,0,0 | 406 |
| IRP4 | 819a042bf1a8cc20363ec55e5b34b68fffb6fdd030ddc0b5dc92071471858433 | 0,427,0,0 | 310 |
| IRP5 | 5963a2b2bf1ba155b70236cdff6d2b8a4dca6ede778d76ce913aadbc4b132c24 | 0,425,0,0 | 312 |
| IRP6 | 14653351c5b83836d728acb2b25a4b033e66c84edbf5a0872be7a8c8e693b191 | 0,513,0,0 | 224 |

All F6 16384 bytes. IRP-6 bank0/2/3 identical, so actual visible kernels and map-service code unchanged. ORG gap is measured unallocated address space, not necessarily available contiguous code. IRP-6 gaps bank0/1/2/3 = 190/224/105/190, largest 109/32/20/109. All seven static value-agnostic stack analyses max 8 bytes, min SP F7, conditional legitimate state; 1200 cold frames per C9/6 actual instruction breakpoint replay max observed 6 bytes, min SP F9. No exhaustive arbitrary-RAM proof.

## Actual RGB corpus (stock Gopher)

Each of seven ROMs ran 720 dense + 768 broad + 288 death + 418 witness frames, total 15,358/15,358 regular 262. C9 reproduced all 1776 original graphics reference hashes and 58 controller-history RGB references exactly. All six experiments paired 13,164 total frames with zero protected yellow/brown/gold/red/HUD coordinate-hash deviations or new extra-white increase. Directed geometry/phase tests are synthetic initial states; 58 contiguous history replays use genuine pins but injected start. Predeclared metrics in ACCEPTANCE.md.

| Metric | C9 | IRP1 | IRP2 | IRP3 | IRP4 | IRP5 | IRP6 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Dense max absence | 11 | 11 | 8 | 8 | 8 | 8 | 8 |
| Dense near absent | 364 | 364 | 372 | 372 | 364 | 364 | 364 |
| Dense full | 320 | 320 | 320 | 320 | 320 | 320 | 320 |
| Broad full | 1595 | 1595 | 1593 | 1593 | 1593 | 1593 | 1595 |
| Broad max absence | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| Death RGB differences | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Witness overall max | 11 | 11 | 11 | 11 | 11 | 11 | 11 |

IRP-6 dense per-ID worst absence [8,8,8,3] versus C9 [8,11,11,3]. Held 6933 all three phase sweeps 11→5 (54.5%); 4190 dying actor geometry still 11; 58 actual-history frames exact all builds. IRP6 broad 768/768 RGB identical, death 288/288 RGB identical. Total full/absent exposures unchanged in dense and witness; benefit is distribution, not higher average capacity. Near-player absence unchanged, not improved. Two alternative early policies increased near absence; weighted variant 4 had three cache regressions due no-key path cycle discrepancy; 5 repairs timing but broad regression remains. 6 adds geometry guard. Failed initial layout and all rejected builds preserved. Model research target 5 for whole campaign not achieved.

## Timing, cache, gameplay and audio

Actual official V1 toolchain archive SHA b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b, X11 helper 9f9ea24ba4455e2def84802a656775fabded7c90c19975fad296593804427c37 fresh SMOKE_PASS. Separate stock Gopher 0.57.2 SHA 801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da from approved prior Actions recovery 47931569125. Actual pin readback, F6 and ROM hashes checked. Stella 6.7.1 SHA e1f89b28a26528214f4288498811e1356459ad55498e1e0e00925e876515cee0, two exact critical predecessor sessions per ROM (4/4 262). Stella7 not newly run.

Matched stock C9 and IRP6:

| Timing corpus | Frames/ROM | C9 minimum overscan/tail | IRP6 minimum overscan/tail | Cache improves / worsens |
|---|---:|---|---|---|
| 120 two-frame drop pairs | 240 | +20/+9 | +117/+23 | 80/0 |
| 75 two-frame launch pairs | 150 | +209/+23 | +261/+23 | 40/0 |
| 68 directed fixtures (W001–W013 and historical/stage) | 72 | +93/+22 | +93/+22 | 0/0 |
| XI broad including four former failures | 39 | +652/+22 | +652/+22 | 0/0 |
| Additional key-off geometry + shot stress | 160 | see SUMMARY.json | +1406/+22 | 0/0 |

661/661 regular262 for each; no VBLANK expiration, no regression in compared persistent game fields, no changed pre-stage thresholds. `gate.py` clears old unused queue scratch index71 for both ROMs; all fixture injections explicitly synthetic. 108 paired bank-aware phase profiles: exact planner cost on 95 no-key/collected-key frames; key-lit savings 40–169 CPU cycles in five samples; eight key-off samples cost +24 to +397 cycles. Largest additional path uses real timer and still 262; 160 further stress cases gave no cache or logical regression. This is a workload tradeoff, NOT a blanket CPU speedup nor exhaustive worst-case theorem. Actual timer accumulator/branch tests at WaitBlank 0/1 and F466PreShot 16/17/18/19/20; F464PathLoop boundary 15/16/18; all expected branches. First timer observer filtered the frame transition incorrectly; corrected and retained initial output. The visible kernels are unchanged and exact protected RGB tests support existing TIA deadlines in tested domain; no formal universal per-scanline WCET proof.

Developer reruns of earlier independent test scripts (not independent in this campaign) matched C9 exactly except SHA metadata: 498 frames/ROM, 160 actual door exits, 160 pickups, 160 repeat ignored, 44 bonus awards, eight shot kills, four rollback, cap and high-life existing HUD behavior, console reset. 24 HUD RGB cases and 137 TIA audio observations matched exactly. Score/life >99 limitation inherited, not waived or changed. Stock cold no-POKE replay 4200 frames each using original controller directions/fire with numeric pin readback: 4199 regular262 + same one initial 35-line frame, 4065 active frames, archived state matches 4200/4200, compared persistent fields/audio/visibility/protected pixels identical across both ROMs; full6789 absent1043 near30, per-ID max [1,4,3,1]. No natural visibility improvement proven in that sequence. Cold stack replay 1200 frames per ROM, no threshold hit below F9.

GitHub Actions 47950631037, separate observation-only Gopher v0.57.2 source 2af86eb725739adbf3d9d45cea2ed69eea57da2a and same established frame-flush patch/lmoheadless Go observer. Exact hash native build, real key-blind controller-only gameplay, 4202 frames (4201 regular262 plus startup35), 4068 active, 13 exits across all four rooms, one death, final score300/lives2. 4104 actual gameplay score pixel audits, 97 menu frames, four score increases. Same-execution 2,201,324 native mono samples at 31469 Hz, PCM SHA256 8ac55fc7f230cb7255c5175de5f34accead292a6513f0eeb2f838c8e25f42bd2. H264/AAC 69.953 seconds, 4192 encoded video frames due mux trim/shortest, original raw PCM and frame boundaries retained. AV observer results separate from stock regression; no human play. Artifact ZIP SHA c8cf5a2f010ceb9295d49775aad0795f25ffc4c8b25112d13e3d9353ca7a39b2, native video SHA 6d06a41fd4bf229df25350360101bc3cc90c51c1fe70af1dadf2ee7e6602231f. Local network blocked, prior GitHub Actions solution used, no toolchain replacement.

## Disposition and limitations

Recommend IRP-6 as bounded developer candidate: predeclared dense max improvement ≥2 frames, no measured protected regression, critical margins and cache materially improved. No production promotion. Not full mathematical planner replacement or global optimality proof; no broad renderer changes. Actual visibility gain in synthetic crowded conflict cases only, still a worst 11-frame held dying geometry; natural replay matched C9. No human audition, physical hardware, new Stella7 comparison, universal RIOT alias/WCET or full independent verification. Prior research and 30 tricks inspected; targeted reuse from current project, prior C9/XII/F4.8/XI and original handoff; not an exhaustive audit of every other Atari repository. Evidence grade DEVELOPER_OBSERVED; C9 frozen independent PASS_WITH_LIMITATIONS unaffected. Request MAIN receipt and independent bounded delta verification before any adoption. No additional new scope implied.
