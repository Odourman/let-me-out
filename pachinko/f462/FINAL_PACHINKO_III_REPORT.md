# LET ME OUT! — PACHINKO STRESS TEST III: FINAL DEADLINE GATE / REPAIR HANDOFF

Date: 2026-12-05. Authority: MAIN XIV order https://github.com/Odourman/let-me-out/issues/31#issuecomment-7438909453. Scope: diagnostic only. 
**Disposition: PACHINKO_STRESS_FAIL (synthetic combined-deadline witness reproduced on Gopher2600 0.57.2, Stella 6.7.1 and Stella 7.0). Natural reachability of W007 is not established.** No million-frame campaign or new 5-minute AV: conditional gate failed. No production modification, merge, release, PAL conversion or independent product Verification. G5 remains open; product approval blocked; physical hardware unverified.

## Frozen identity and toolchain

C source a146f62d40701e04d0bb2ef424a0818615268613, SHA-256 0a0d69ff16250e5ffc829644cf586bc6dd0e2a6777a887ee854001b56a2dd9d6, F6 NTSC 16,384 bytes. Native archive from official Drive https://drive.google.com/file/d/1JBuRfN8kOsDNirOniqx0_EdyVFkDcjwj/view , SHA-256 5ee20e8d2fa99e5ec60d468482a0e6cdfd9983305e86bd432501911b7609d1cf, 36 entries CRC checked, both supplied builds and two new local native DASM builds match frozen ROM. Source archive SOURCE_COMMIT checked. Build options: --polish --new-gait --aggression 5 --fast-box --animation-polish --curve-audio --music-v4 --fair-key --dual-priority --fast-touch --event-priority --d3-planner --f-edge --f-horizontal --f-ai --f-four --f-miss --f-tail --f-yellow --f43 --f43-ddr --f44 2 --f45 --f46 1 --f461 --f462.
Official shared Toolchain V1 folder rechecked; archive 1ynafxW-TcJlP6iwzGXKZRqyXzIQ43mb7 SHA-256 b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b. Internal manifest matched. DASM 2.20.14.1 dual smoke build identical; Gopher0.55 smoke 1 success/0 failure; Stella6.7.1 first X11 ImageMagick screenshot failed, PIL replacement smoke showed Fire response and restoration. Project-specific pinned Gopher0.57.2 SHA-256 801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da restored from Actions artifact 15933884958; mapper F6 and version checked. Stella 6.7.1 and 7.0 observer builds qualified by actual 120-byte input readback, controller register readback, frozen ROM hashes and controls. FFmpeg/FFprobe 7.1.5 used for existing AV inspection.
Production frozen. Branch pachinko/f462-c-stress-iii based on developer test harness 2b7bd21ae066b9a54366d86d78e2c589997b3e10. Compare frozen C to diagnostic head 322b42ad55fe5ceacfdda2ab9c583c9be5cc1552: changes confined to workflows, test scripts and diagnostic helper scripts (including inherited developer evidence helpers), no ROM assembly changes.

## 1. Reproduce old 46-cycle combined case

Source original C combined archive SHA-256 80b002e0144319525c44ad3a80b461853290a6fb5dfcb2e052190fadb090fe9c, https://drive.google.com/file/d/12t8NmyAF-Xi8qOGRSfJ9PKcR1AuTc-Vh/view . Actual original debugger input prefix replayed through sequence 4273. C reproduced FR76 SL256 CL136, INTIM=$01 remainder=$2E, 46 CPU cycles to INTIM=0, 110 to underflow, 262 completed scanlines, SPmin F9. Previous F461 archive SHA-256 39f54528a2df0978f6b2f3624376164aacf8bf69977bc628ae8b4b793b06fdcf, https://drive.google.com/file/d/1yhfkRhbV59Cmk0U4nFeehs_0DITI6lmZ/view . Matched old fixture F461 FR76 SL254 CL55, 225 to zero, 289 to underflow, 262. Gameplay starts SL231 CL-47 in both; gameplay-entry RAM differs only scratch $DB. Exact C and F461 comparisons used real instructions, not cycle-estimate model.
Physical deadline is start SL258 CL-68; C +84 CPU cycles, F461 +263 CPU cycles. Do not equate timer-zero margin with physical deadline, or use CL0 as the scanline start. Some original local raw JSON margin fields used CL0; corrected values here. Expired timer wrapping does not yield valid positive remaining cycles.

| Phase (entry to next entry) | F461 | C | C-F461 |
|---|---:|---:|---:|
| Gameplay to MoveNPC | 761 | 956 | +195 |
| MoveNPC to Touch | 835 | 819 | -16 |
| Touch to FinishEvents | 131 | 131 | 0 |
| FinishEvents to SkipUpdate | 37 | 37 | 0 |
| SkipUpdate to first Overscan | 18 | 18 | 0 |
| Total | 1782 | 1961 | +179 |

Inclusive call costs (not additive with enclosing phases): old CheckPoint 155/155/174 vs C 340/195/139; old HitPoint 48/48/48 vs C 59/59 with one wall-cache hit; old ShotTarget 90/90/109 vs C 246/91/110; old HitBox 72/72 vs C 58/58; StepShot 441 vs 446; FireNewShot 688 vs 878; F461ShotSound 33 both. In C the first envelope scan consumes 163 cycles before falling through to exact target scan. Two mandatory projectile steps and two NPC attempts; no optional third executed. The label F46ExtraStep is also used for the mandatory second step, not proof of a third. The compressed box work saves cycles, but expensive envelope fallback dominates.

## 2. New W007 — exact failure and negative controls

Provisional identifier LMO-PACH-007. Full fixture 120 bytes in pachinko/f462/fixture007.json; reproduction scripts reproduce007.py and stella007.py. Start at Frame PC F02C after cold boot and short neutral/start prefix, read back $80..$F7, press RIGHT+DOWN+FIRE, advance two frame boundaries (previous frame then completed injected test). Before: room0 tier11 clock3 quota3, player(4,8), four alive NPC(12,8),(11,35),(7,51),(10,61), carrier3 hidden key, Hunt1, lives3, score0, shot inactive. All actor boxes map-legal and nonoverlapping at injection. Room0 at capped tier11 is not forbidden by room-selection code. Quota and FrameClock can be separately affected by room initialization, but entire state is intentionally injected and not a proven naturally reachable state. Do not treat this as new blind/controller-only input witness. Exact game result: player remains (4,8), projectile active at (13,18), fourth NPC moves to (7,61), clock4; C vs F461 post-state differs only scratch $8F and $DB. No missed-target or false-wall claim from W007.
Local original 3-fixture prefix, separate minimal cold-start reproduction and GitHub plain replay, trace replay and controls all establish result. At next Frame PC the previous TV FRAME raster can still show 262; actual completed-frame readback after VSYNC is 264. Plain replay removes instruction observer as cause. C exact trace first Overscan SL259 CL31, INTIM AC, TIMINT true, physical margin -109; F461 same fixture SL257 CL7, INTIM1 remainder13, +51 physical margin, 13 to zero, 77 to underflow. Both start Gameplay SL231 CL-35. Delta 160 CPU cycles on matched W007; not interchangeable with 179-cycle original crowd fixture. Candidate VBLANK first WaitBlank 591 to zero, 655 to underflow (not the failing phase); stack min F9. C first complete frame 264 on Gopher, 262 controls. Confirmed C/F461 plain and traced state returns in CI.

| W007 control | Gameplay | NPC phase | Touch | Tail | Total | Margin to SL258 | Completed raster |
|---|---:|---:|---:|---:|---:|---:|---:|
| C exact | 1078 | 835 | 182 | 55 | 2150 | -109 | 264 |
| C neutral | 92 | 835 | 182 | 55 | 1164 | +877 | 262 |
| C UP+FIRE | 634 | 835 | 182 | 55 | 1706 | +335 | 262 |
| C forced idle quota | 1078 | 36 | 182 | 55 | 1351 | +690 | 262 |
| F461 exact | — | — | — | — | 1990 | +51 | 262 |

Inclusive W007 calls: FireNewShot1000, Gameplay1065, CheckPoint358/271/196, ShotTarget264/167/167, StepShot569, HitPoint59 twice plus same-cell cache reuse once, two HitBox70, MoveNPC829, Touch179; F461ShotSound14 (sound priority). Initial envelope 124 cycles before exact fallback; four candidate checks, final idx0 can be possible target. Three later full target checks with expensive axis rejection; no third projectile step. Two NPC attempts. FinishEvents is already late. Diagonal aim plus Fire does not require successful player displacement; input and resulting shot are correct. Audio not the isolated root.
Stella 6.7.1 and 7.0 observer runs 47530268876: C exact [262,264], F461 exact [262,262], C and F461 neutral [262,262]; all readback 120/120, physical pins SWCHA $5F / INPT4 $30 exact, $FF/$B0 neutral; exact public post-state differences to Gopher empty. Initial stack/beam and bank histories are not asserted bit-identical across emulators; bank 3/0 at frame boundaries and actual transitions recorded. Stella text stick description is not oracle; numeric register bits are. This is cross-emulator matched gameplay state, not hardware proof. 
First expanded local sweep 998 overscan observations no expiry, min41 cycles to timer zero, timeout interrupted planned matrix. The sweep reads previous raster at Frame PC; only 997 tested completed fixture raster readbacks plus previous startup/initial raster are aligned, final fixture raster not closed. No pass claim for unexecuted cases. Subsequent targeted fallback sweep triggered new expiry and exact closed-frame reproduction above. Preserve partial sweep and failed harness logs. No new natural dense P1 located; no claim natural reachability or universal WCET. 

## 3. Historical regression results (own Pachinko III)

12 archived unique natural streams replayed by actual Gopher: 3 locally and 9 Actions, 14,881 step calls / 14,869 regular 262 / 12 cold 35 / 13,711 active. No raster failure. Each input SHA preserved; not proof state equivalence to old faulty ROM; scratch/gameplay path divergence at frame26 for F46 historical, at33 for W005,99 W006. Prior natural F46 and F461 failures remain valid. 
| Trace | Steps | Active |
|---|---:|---:|
| aggressive777 |1305|1207|
| panic4601 |1140|1042|
| panic4602 |926|901|
| blind4604 |716|667|
| panic4606 |840|767|
| panic4603 |430|381|
| blind4605 |465|416|
| panic777 |922|873|
| diagonal461201 |1290|1192|
| blind4603 |1372|1213|
| blind461202 |4563|4189|
| blind777 |912|863|

Six explicitly matched gameplay-entry RAM witness replays, separate from natural: historical old negative baseline reproduced, C 262, no public observable diff. Margins to SL258 in CPU cycles:
| Named witness | Old margin | C margin | Old raster | C raster |
|---|---:|---:|---:|---:|
| W001 | -77 |399|264|262|
| W002 |0|541|263|262|
| W003 |-6|418|263|262|
| W004 |-15|319|263|262|
| W005 |-68|347|264|262|
| W006 |-109|168|264|262|
W002 C actual 541, normalized entry difference +15 gives556; W006 +168 below prior engineering +200 target, no failure itself. Historical 7120 exact/diagonal/neutral/no-fire: four 7180-step traces, 28,716 regular262, four cold35, archived prefix verified, zero failures. Not deduplicated active frame count. No million-frame total claimed.

## 4. Graphics/gameplay/stack regressions (own bounded suites)

P2 Guided4604 frames368–393 all26 regular262, exact public state matches reference, no extra/missing yellow. Both video banks 96 fixture poses (95 regular262, one cold35), zero extra/missing. Matrix two bottom-door rooms, four X positions, six poses, shot off/on. Actual TIA write trace PF2 completed at cycle3 and GRP0 cycle6 (CL -59/-50 after write). Previous PF2 repair retained at observed writes. 
Raster suites 1776 synthetic frames (720 edge,768 broad,288 death), all262. Zero extra red, white, yellow or gold; zero missing red player/player/shot/wall/lit key per oracle. NPC flicker is separate: broad max absence [2,2,2,4] frames; edge [8,11,11,3], death [0,1,0,0]. Broad all-four simultaneous 48/768; edge simultaneous0 400/720, simultaneous1 320/720; death partial80. Do not equate pixel oracle success with no flicker, or make exhaustive visual guarantees. 384+128 other synthetic budget fixtures, zero timer expiries, min WaitBlank135/363, Overscan492/467 to zero; not the adversarial 46-cycle series.
Behavior all four rooms: 256 movement,64 neutral,48 wall,4 reset,8 each direction/fire repeat/release, PASS. 320 door frames no missing/extra,64 score cases,160 kills,64 pickups. Events158 failures0. AI32 cases,37 stalls/880 opportunities,101 reversals,6 contacts, distance2223→1341 (best1282), same bounded prior counters. Death648 regular262,96 NPC animation frames,288 player frames,8 resets, red RGB255/141/141. Aim64 launches and64 neutral,32 first-wall/32 first-target, zero contradictory, 128 displacement observations including32 three-step and96 two-step; no W007 optional third. Stack 1634 replay frames observed SPmin F9 (6 bytes), F8/F7 unhit. Stock Stella both versions eight dirs, neutral, Fire visible, wrong-port negative, reset PASS. No comprehensive proof of every collision/cache state, audio event, passage, overlap, flicker or hardware. User's conditional 13-profile million-frame campaign and new AV not run on failed candidate.
Developer-supplied existing same-execution TIA AV inspected rather than generating new recording. Official Drive archive 1QjoBqaW4Lil6eS0piOfQ7kQ0l__tzbz5 SHA-256 ee6630025d60c03cb9e76249f7f0a80fa6d05a5e2424b9d64d9b2f685f15f860 CRC OK. FFprobe 31.122s, H264 640x480 60000/1001,1865 encoded frames, AAC mono32kHz. Source mixer WAV 979356 samples mono16-bit31469 Hz, PCM SHA e19289de239e2663364814a006ad2a9aaac58f6ad2cf9c3655a506cd3ec5c1a6 matches raw suffix after 71 cold-start samples. Frame CSV includes 1870 frames incl cold35 then1869 regular262; video log active1538, three exits, three deaths, score90, lives0. Decoded AAC mean -26.2dBFS/max -11.2dBFS; non-silent, no measured peak clipping. Capture/source provenance verified, not new independent AV, no listening-based or exhaustive music/event correctness claim.

## 5. Reproduction evidence and next authorized repair recommendation

Do not patch C from Pachinko. Preserve P2 and successful old witness repairs. Optimize ShotTarget dense fallback worst case, not just average: avoid prefilter plus repeated complete scan, e.g. carry a bounded candidate mask into exact descending-priority tests or use cheaper direct exact path if proven cost bound. This is recommendation only; RAM/scratch lifetime and exact priority must be demonstrated by ROM DEVELOPMENT. Preserve first wall, first target, complete hitbox checks, exact shot muzzle and mandatory steps, timer-gated optional third step, AI two attempts and cadence, collision semantics, event order, graphics and sound. No omitted checks or skipped updates to mask timing. W007 currently -109 physical margin: +309 net CPU cycles would reach engineering +200; not a new binding requirement. First next gate include W001–007, 12 historical natural input streams and exact W007 synthetic fixture with both Gopher/Stella, unchanged prior pixel suite. Separate natural reachability investigation recommended; no assumption of reachability from legal geometry alone. Only after no product blocker, resume broad 13-profile 1M deduplicated active campaign.
Harness negatives: original W007 CI trace tried LogicUpdate breakpoint at wrong phase, 5 traces failed; fixed Gameplay breakpoint, all five re-executed PASS (diagnostic job success means expected outcomes asserted, NOT C timing pass). Original two plain jobs passed. Initial bounded regression workflows incorrectly renamed input artifact, no valid result; corrected to F462-native-1 and re-ran all bounded jobs. Local expanded sweep timeout preserved. No production changes.
Run/evidence index:
- immediate reports issue comments 7439403985 / 7439614081.
- https://github.com/Odourman/let-me-out/actions/runs/47530137493 — plain C264 / F461262, original failed trace harness. C exact plain artifact15936014748, F46115936658562. C plain official Drive https://drive.google.com/file/d/1Jy9FQu387-Dn49_bmXqCbTJo1WfYVPVs/view SHA86d23ccade52096dea30e765fd2fd0d41126b3ed9ce513170010cc159425d7cd verified.
- https://github.com/Odourman/let-me-out/actions/runs/47530661693 — corrected traces all five expected; C exact15936993725, F461 exact15936299493, C neutral15937595125, C upfire15936414202, C quotaidle15936674581.
- https://github.com/Odourman/let-me-out/actions/runs/47530268876 — Stella6.7.1/7.0 matched W007, exact and neutral.
- https://github.com/Odourman/let-me-out/actions/runs/47529502113 — nine archived natural streams (three others local).
- https://github.com/Odourman/let-me-out/actions/runs/47529502078 — six matched old witnesses.
- https://github.com/Odourman/let-me-out/actions/runs/47529502095 — historical 7120 controls.
- https://github.com/Odourman/let-me-out/actions/runs/47529502105 — edge natural and 96 fixtures.
- https://github.com/Odourman/let-me-out/actions/runs/47530661700 — behavior/raster/stock Stella.
- https://github.com/Odourman/let-me-out/actions/runs/47530661705 — AI/rules.
- https://github.com/Odourman/let-me-out/actions/runs/47530661709 — events.
- https://github.com/Odourman/let-me-out/actions/runs/47530661744 — aim/death.
- https://github.com/Odourman/let-me-out/actions/runs/47530661734 — stack.
Final: PACHINKO_STRESS_FAIL; targeted deadline gate fails on a reproducible synthetic combined-load witness, no natural W007 established. Historical natural and matched W001–006 pass bounded; P2 passes bounded; no full gameplay or product verification. No million campaign/new AV. Production remains frozen.
