# PACHINKO IV — final deadline gate, F4.6.3 variant 8
## Disposition: PACHINKO_STRESS_FAIL (W008)
Authority: https://github.com/Odourman/let-me-out/issues/31#issuecomment-7442993725. Development delivery: https://github.com/Odourman/let-me-out/issues/31#issuecomment-7441642125.
Frozen source 43a111a2b9b702c2ddb58a1c891658231fad183d; SHA-256 a9a48fd62ca828f7463dc76f2fc15039d7c215babd9c9c6c33be3bae9ffb2e9b; F6 NTSC 16384 bytes. No production modification, new build candidate, release, merge, PAL conversion or independent product Verification. Conditional million-active-frame/13-profile and five-minute AV campaigns NOT STARTED because the initial gate failed. G5_FORMAL_OPEN; PRODUCT_APPROVAL_BLOCKED; INDEPENDENT_VERIFICATION=NOT_RUN; PHYSICAL_HARDWARE_UNVERIFIED. No new development order issued to ROM DEVELOPMENT IX.

## Identity and tools
Native delivery ZIP https://drive.google.com/file/d/1sBSqxUONepnK2Kw9CHR5J-38oL0XiEUN/view SHA524b53b7b31b3ec686bb1ef8d1960f7d2e4cdf7b7bf5035d72bbc023a444885e, 36 entries CRC pass. SOURCE_COMMIT exact; two embedded BINs plus two fresh local native DASM builds byte-identical to frozen SHA. Recipe through --f463 per developer. C baseline SHA0a0d69ff16250e5ffc829644cf586bc6dd0e2a6777a887ee854001b56a2dd9d6; bank diff bytes [0,0,1017,0]. Video and audio bank code unchanged.
Approved shared V1 toolchain re-fetched from official folder 1Kk5e-WePyS9Abz8On0nRBGpcWVuBvh4F; archive SHA b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b, internal manifest checked. Native DASM 2.20.14.1 dual smoke match, Gopher0.55 smoke 1 success/0 failures. Stella6.7.1 ImageMagick X11 screenshot failed; PIL/Xvfb replacement checked actual Fire color and restoration. FFmpeg/FFprobe7.1.5 available. Separate pinned project Gopher0.57.2 stock binary SHA801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da restored from prior artifact; actual HEADLESS/version/F6 readback. Stella observer logging separately built from release tags and qualified by exact 120-byte injected RAM, joystick register readback, public post-state comparisons, neutral controls and frozen C reference. Not full machine-state equivalence or hardware proof.

## Historical and directed CI
Run https://github.com/Odourman/let-me-out/actions/runs/47554039378 — 42/42 jobs concluded success. Success of W008 reproduction jobs means expected failure reproduced, not product PASS.
All twelve preserved natural input traces replayed: 14881 completed steps, 14869 regular262, 13711 active per recorded classifier, zero bad, 12 startup35. Distinct input hashes preserved in logs; these are old corpus replays, NOT new deduplicated campaign exposure. First state divergences at frame26, 33 or 99; do not claim identical natural machine trajectories.
| Input | Frames | Active |
|---|---:|---:|
|panic4602|926|901|
|panic4603|430|381|
|blind4604|716|667|
|diagonal461201|1290|1192|
|blind461202|4563|4189|
|aggressive777|1305|1207|
|panic4606|840|767|
|blind4603|1372|1213|
|blind777|912|863|
|panic777|922|873|
|panic4601|1140|1042|
|blind4605|465|416|
All six matched historical natural failure states: old fault reappeared, candidate262, empty public diff. Physical margins:
| Witness | Old raster | Old margin | V8 margin |
|---|---:|---:|---:|
|W001 blind4604|264|-77|448|
|W002 aggressive777|263|0|548 (normalized563)|
|W003 blind777|263|-6|444|
|W004 panic777|263|-15|369|
|W005 blind461202|264|-68|422|
|W006 diagonal461201|264|-109|247|
|W007 injected|264|-109|293|
Local W007 V8 255 cycles to timer zero,319 to underflow,SP F9. C exact negative264. Stella6.7.1/7.0 W007 V8 and F461 positive reference262, exact initial and public state match. W007 synthetic, not natural.
Prior 7120 four exact/nofire/diagonal/neutral replays 4x7180 steps, 4x7179 regular262, zero bad; archive prefix verified.
Additional bounded seed stress 10000 completed, 9977 regular262,9143 active,5 resets,zero bad; not deduplicated new campaign. Aim: 64 launches,64 neutral,0 contradictory,32 first-wall,32 first-target; 128 measured projectile deltas in {2,3}. AI32 cases,880 opportunities,37 stalls,101 reversals,6 reached. Rules320 door frames missing0 extra0,64 score cases,160 kills,64 pickups. Death648 frames all262; eight reset cases. Stack replay1634 frames, minimum instruction SP F9 (6 bytes). No exhaustive stack/bank proof. Natural P2 Guided4604 f368–393 all26 regular262 and no extra/missing yellow; 96 injected pose/bank/shot fixtures (95 regular262, one cold35), zero extra/missing. No new broad flimmer/AV/longplay/audio or full protected-rule qualification after gate failure; previous evidence remains, not counted as current tests.

## Original 129-cycle concern / model / new bounded search
Old crowd exact debugger prefix: V8 first Overscan FR76 SL255 CL115, INTIM03 remainder01, 129 to zero,193 to underflow,+167 physical, completed262. These margins are not interchangeable. Re-executed developer frozen compiled target model 800000 paths,1442345 wall-clear points, zero hit-order mismatch; sampled max C784/V8 583, +315 delta recovered at group0 row14533: BX79 BY248 dx0 dy0 length4 wall4, NX182,161,134,80 NY174,132,246,243,Life24,24,0,0; C180 V8495 cycles. Offscreen stationary geometry is not a valid natural projectile path. Separate geometric model15733 legal player/4-live NPC placements, actual eight projectile directions and map wall checks,54073 tested wall-clear points, zero hit-order mismatch; max path C716/V8583, max delta+160. Actual 231 distinct model-ranked synthetic fixtures all262, min physical46/timer-zero8. Then 390 completed neighborhood fixtures, one263; 2771 generated not executed, stopped affected shard on new fault. Total621 injected fixtures:620 regular262,1 regular263; rooms0/1/2/3 289/58/131/143,338 launch fixtures; minimum WaitBlank to zero205. These are geometry-valid synthetic states, not 621 natural gameplay frames. Model not TIA/handler or universal WCET. Compiled box/point model rerun all524288 coordinate/map cases, raw-map oracle zero mismatch, maxima71/59 unchanged; separate arithmetic3072 per modular axis and65536 AABB pairs equivalent. Model rank includes hypothetical2/3/4-point paths without live timer gate.

## LMO-PACH-008: exact reproduction and isolation
Fixture008.json, 120 bytes $80..$F7, input SHA3c9d6294382321a018827dcd166f2bafeac4766c609615a46ecfacef14e52bcb. Room2 tier0 clock3 quota2, player(24,145), shot0, four live NPCs(98,144),(37,139),(106,136),(14,143), NDir1,6,8,13, hidden carrier3, lives3, points0, Hunt1. All 8x9 boxes map-legal and nonoverlapping. LEFT+UP+FIRE, valid directional fire, player stationary; muzzle(24,145), two substeps (23,144),(22,143), no third; NPC2 first attempt blocked by actor0, fallback to(106,138). Injection intentionally changes state; exact natural reachability NOT established. No new natural stream claimed.
Local cold-start plain and traced Gopher runs both263, CI independent plain and trace agree. Actual completed frame read after VSYNC, not stale previous raster. Exact initial and public post-state C vs V8 match, scratch differences $8F and $DB only; actual Gameplay entry SL231 CL-53 equal, WaitBlank zero819/underflow883 both. V8 first Overscan SL258 CL-32, INTIM00 remn0E TIMINT=false, physical deadline SL258 CL-68 missed by12 cycles; 14 cycles left to timer underflow. C first Overscan SL256 CL-56, zero110/underflow174, physical+148. Same physical deadline. SPmin F9. Controls V8 neutral262/+890; UP+FIRE262/+278; LEFT+UP nofire262/+660; forced idle quota262/+821 (last alters fixture). 
Stella6.7.1 and7.0 exact V8 [262,263], C [262,262], both neutral [262,262]. Initial 120-byte readback true, exact pins SWCHA175/$AF and fire48/$30, public post-state diff to Gopher empty. Neutral pins255/$FF and176/$B0. Cross-emulator reproduced; no complete machine-state equality/hardware claim.
| Actual phase cycles | C | V8 | Delta |
|---|---:|---:|---:|
|Gameplay to MoveNPC|896|994|+98|
|MoveNPC to Touch|811|869|+58|
|Touch to FinishEvents|131|135|+4|
|FinishEvents to SkipUpdate|37|37|0|
|SkipUpdate to Overscan|24|24|0|
|Total|1899|2059|+160|
Inclusive call cost entry through RTS, excludes caller JSR; nested costs not additive. ShotTarget muzzle150→188 (internal reentry counted once), steps91→128 and91→117, sum332→433 (+101). F44CheckPoint244/195/204→281/231/229. HitPoint59x3→58x3; no same-cell hit because of X then Y cell boundaries. StepShot501→562; Fire sound14 both; HitBox58x2→57x2. NPC Y-first rejection: four X-far/Y-near actor evaluations over two attempts, +12 cycles each (+48), remaining phase delta layout/prebias. Touch prebias adds4. No optional third step (F46ExtraStep label is mandatory second). Not a hit precision bug on this fixture: same public game result delivered too late.

## Repair recommendation to MAIN XIV (not implementation authorization)
Combined worst-path optimization of target filtering/exact scan AND NPC overlap axis rejection. Do not select axis order globally from just one witness; W007 improved402 cycles, W008 regressed160. Preserve ordered wall-first exact hit, descending actor priority, cache invalidation, no skipped simulation, no rule/velocity/AI/graphics/audio changes. Check physical beam deadline independently of TIMINT. Engineering +200 margin at W008 would require212 net cycles recovery; not binding universal threshold. Preserve all old negative states, W008 exact injection and controls and all 12 natural inputs. Next candidate must pass all eight and expand combined deadline neighborhood tests before natural million campaign; no new development step authorized here.

## Evidence and limits
Immediate failure report https://github.com/Odourman/let-me-out/issues/31#issuecomment-7443149530.
Local evidence archive https://drive.google.com/file/d/1l3-gZYrRIuZsDDWZIhk5PELeEbaL1DNk/view SHA b597e62e5d8b8d31078ec238199e33bd1ccbfa9f5698fbe7b9c31356ec023123,1276668 bytes,104 ZIP entries and103 SHA manifest entries verified; includes exact input, raw traces, all621 synthetic rows, models, builds, smoke/negative diagnostics, controls and screenshots. Stella6.7.1 https://drive.google.com/file/d/1SoPNQ0uRDr-8_caCpwHT-DKe2qa-mZSl/view SHA22dbee4d0f59480fc1d57cc10ea3c0edf142edb946b012df7dcc1e7c38c987ce; Stella7.0 https://drive.google.com/file/d/18-fMF6T8L7nzA-Bhago5S5gcPdkWhbA5/view SHA3e998465683a52758f4ebead74b4d6921de6356059867e30c86e3d172c2112c3. Official project folder confirmed by metadata. All CI evidence in run above. Diagnostic branch pachinko/f463-v8-stress-iv. Previous negative smoke and incomplete sweep artifacts preserved. Previous developer campaigns not counted as new active exposure. No million/AV because explicit stop gate. New failure synthetic, not proven naturally reachable; nevertheless map-legal, matched-state, reproduced real emulation raster overrun. Final: reject frozen V8 for this deadline gate; await MAIN disposition.
