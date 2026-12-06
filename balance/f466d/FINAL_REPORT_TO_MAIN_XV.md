# BALANCE LAB I — Final handoff to MAIN XV (2026-12-06)

**BALANCE_EXPERIMENTS_COMPLETE_WITH_LIMITATIONS / NO_PROVEN_SUPERIOR_VARIANT / RETAIN_D / REWARD_AUDITION_ONLY.** Developer-observed, not independent product verification.

Authority: [MAIN XV work order](https://github.com/Odourman/let-me-out/issues/31#issuecomment-7460113501). Frozen D production 80dcab4d0767a4c648dee20998db0fd9e0290d3c / native 8d36cd4ecfaba3066f1e1d92be0ec021758bb6ce. Experiment source 147070b8de94d50e5d4ce7d41941869a16e445bc, CI source f39bafbc05fa3522666af61fd5849c89d4e1ae6b. Isolated branch from PACH VII test descendant f7436a3e69ff9bc69dc2fc148e8a75fb2339a863. No main/production changes.

All four native F6/NTSC 16384-byte builds reproduced twice, and CI independently double-built all four. Approved V1 shared toolchain actual SMOKE_PASS using official X11 helper. Stock Gopher0.57.2 separately qualified, 4x320 direct observer parity with zero discrepancies. CI run [47670327748](https://github.com/Odourman/let-me-out/actions/runs/47670327748) 43/43 SUCCESS; all 43 artifact ZIPs downloaded/CRC-checked. Source changes only ArcadeLifeCheck #5→#3 and/or CurveOffsets table late entry 12→8; native binary diff map-service offsets 0x29b1 and 0x29e5 respectively, not reused B offsets. No permanent RAM addition or creative rule changes.

| Variant | Speed | First extra life | SHA256 |
|---|---|---|---|
| D | 20/30/40 | 500 | c0e7e27c2ed8aacceac49d2e88a695027afb6ee0483f5e64ea76f31cfdf6a3b9 |
| REWARD | 20/30/40 | 300 | de983294ddb6f79481d48fdc65328d0991f56e95cb44862dd6fff02a30e4ca25 |
| LATE36 | 20/30/36 | 500 | 40a309d95c817f1a66715261a39524e094a809cc0df3fb259e640a0c8a243d9d |
| COMBINED | 20/30/36 | 300 | cfa61953730424efdd9e94871e8c47270284fbbc777104e046aed669457bf299 |

## Results
Local 64 sessions, 8 profiles x2 seeds x4, 272000 steps, 253670 active. All regular frames 262; no reported or audited gameplay, score, cache, raster or pin mismatch. Prior local observer only ASCII identity digest patched per ROM; CI new source-built independently parity-tested.

| Variant | exits | deaths | earned score | peak | bonus lives | kill-all exits |
|---|---:|---:|---:|---:|---:|---:|
| D |75|112|2610|315|0|39|
| REWARD |75|112|2610|315|1|39|
| LATE36 |73|113|2205|270|0|41|
| COMBINED |73|113|2205|270|0|41|

Human-limited proxy CI 40 sessions, five profiles x2 new seeds x4, 280000 steps, 238752 active; all four identical 24 exits/230 deaths/1485 earned/peak270/0 bonuses, reached only tiers0–2. Not human testers. Delayed public-equivalent position, short held controls, missed aim, jitter. No hidden carrier. Profile pair results per variant: beginner 1/50/90; panic 3/61/270; aggressive 2/55/0; cautious 2/24/225; experienced score 16/40/900. Early game unaffected by all tested parameters. Local high-tier exposure limited.

Two actual 300.373s recordings each 18039 regular frames, same-execution 9452436 TIA samples at 31469Hz, full FFmpeg decode clean. D 45 exits/19 deaths/1350 earned/peak720/1 bonus (first at frame11195 score540), REWARD 41/27/900/405/1 (first frame5987 score315). Both reached tier11, all deaths after key. Single matched pair and overlapping prefix with local seed, not independent or causal proof. Reward is earlier, but not demonstrated superior. No speed reduction adoption. Preserve D; offer REWARD for actual human audition. 360 and 24/30/36 not tested; further parameters not warranted by current limited discrimination.

Technical: 32/32 actual directed threshold cases (prepared fixtures), 48/48 tier speed cases (60 frames each), 60 named timing fixtures per variant yielding 272 measured frames all 262, no cache mismatches (separately recomputed). W001–W013 and hot variants, R466-17-3, R466-05-4, P7-near-399; physical overscan minimum 109 cycles, frame tail 22, directed WaitBlank 135. REWARD full natural-history witnesses reproduced WaitBlank59/entry182/tail22. Stack SP F9 observed, no new RIOT allocation; regular Gopher frame tests passed. No global WCET claim. No new full candidate-specific Stella6.7.1/7.0 campaign, physical cartridge test, exhaustive pixel/audio/register oracle or real human tests. Common Stella smoke only. No independent product verification.

## Delivery
[Full report](https://drive.google.com/file/d/1Fvas6qJd362ejPQQOS1js0vw5EzEXQk_/view) includes full methods, SHA identities, per-group results and limits. [Official Drive folder](https://drive.google.com/drive/folders/1HJwAJlT0TZpvR93g8MtmpCtg0iZVjw7u). [12-ZIP archive index](https://drive.google.com/file/d/1crkPwK_Pl1qmmSWBXEyiyq0rlY_-ifxU/view). 12 independent ZIP parts contain original source ZIP, both native builds of each variant, raw local/CI logs, all 43 CI artifacts including AV/PCM, directed fixtures, histories, summary JSON, scripts and SHA256SUMS. Each locally CRC-tested. Original monolithic ZIP 125021851 bytes SHA256 64da38c7a1bae075d8f6d1fe44557cf2cf173730415650a017ef519a412de67e rejected for upload size; replaced on Drive with 12 verified parts. Drive SHA256 and correct parent readback 18/18 for all parts, 4 ROMs and 2 MP4s.
- [D ROM](https://drive.google.com/file/d/1MRYAp-QIX2NBeQqdUsg-kvGZ-wy-lL17/view)
- [REWARD ROM](https://drive.google.com/file/d/1koSA22XE9r0OhqFsawbqCHv3K4krBHcY/view)
- [LATE36 ROM](https://drive.google.com/file/d/1rEPYTRBB_93hzEwFs8D3RzpyWJd3goVQ/view)
- [COMBINED ROM](https://drive.google.com/file/d/1YyJdG07YKvilTFjUWu0B_XbgEEntAmlg/view)
- [D actual gameplay and TIA audio](https://drive.google.com/file/d/15Y1l6TCrhmncUnD7gZ0I81aigHkZBWJ9/view)
- [REWARD actual gameplay and TIA audio](https://drive.google.com/file/d/1y6qeAuHbH_5mQi--inei6oSQZK7b-4aZ/view)

G5_FORMAL_OPEN; INDEPENDENT_VERIFICATION=NOT_RUN; physical hardware UNVERIFIED. No production integration, merge, release, PAL or mapper change. MAIN decides future scope.
