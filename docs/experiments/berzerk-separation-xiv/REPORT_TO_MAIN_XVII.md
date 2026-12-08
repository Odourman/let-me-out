# LET ME OUT! — ROM DEVELOPMENT XIV → MAIN XVII
## BZ-4 — DEVELOPER_PASS_WITH_LIMITATIONS / independent and user audition pending
2026-12-08. Binding MAIN/user order https://github.com/Odourman/let-me-out/issues/31#issuecomment-7525752802. Live authority and AGENTS read; exact independent IRP6 input, no production promotion. New isolated branch experiment/irp6-berzerk-separation-20261208, tested code aa01fe7ca35628b2efedca2daa8ed2aa91c2c28e, based on f1483be7f91d77bbe8758bfe570f9a886fd13547. Five changed source Git blobs read back and equal local hashes. C9 and IRP6 frozen unchanged. No independent verdict, no claim of product readiness or all-state flicker-free.

## Reference and implementation
28C3 technical presentation p78, https://fahrplan.events.ccc.de/congress/2011/Fahrplan/attachments/2004_28c3-4711-Ultimate_Atari_2600_Talk.pdf, confirms gameplay separation of enemies on scanlines for Berzerk. PDF text inspected, screenshot retrieval failed. Commented original disassembly https://www.qotile.net/minidig/disassembly/berzerk.asm inaccessible; original NTSC ROM not executed. This is our original implementation of the documented principle, not exact Berzerk code or gameplay reproduction. IRP6 interval [SetupTable[Y],Y+9); actual setup lead up to six rows. Native BZCalc predicts the scheduled actor's vertical candidates, checks active/dying peer intervals, masks blocked vertical directions, resolves existing conflict outward when only one side free, switches to original legal cardinal pursuit horizontal alternatives otherwise. Stable ID breaks equal-Y symmetry. Original wall/actor collision, stride, two attempts, gait, key, shot, score and audio remain. No teleports, permanent lanes or hitbox/display offset. BZ1 strict early precompute, BZ2 flexible fallback, BZ3 strict with separated legal spawn heights, BZ4 moves separation after existing F466PreShot and uses existing timer gating (shot>=22 ticks, no shot>=19). BZ5 uses conservative maximum four-pixel hunt stride instead of actual forthcoming stride. BZ4 selected: avoids unnecessarily restrictive estimate, strong natural result, no new persistent RAM, no added subroutine stack, visible banks unchanged. BZ1/2 do not consistently improve natural visibility, BZ3 gate skips in crowded states; negative runs preserved. BZ4 retains optional gate skips when budget limited, so no invariant of zero overlaps. BZ4 uses prior Hunt for stride prediction (new fire can alter it before movement). Spawn table Y changes first-room 137→134, other-room 40→38 and 137→134; original X, direction, random forms/key carrier unchanged, legal original map positions. No independent special key-rendering change. Current pursuit and spawn routes are intentionally different; tradeoff in difficulty disclosed below.

## Native build and tools
Approved toolchain V1 archive SHA256 b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b, official X11 helper SHA256 9f9ea24ba4455e2def84802a656775fabded7c90c19975fad296593804427c37. Actual fresh SMOKE_PASS, log retained. Native DASM 2.20.14.1; separate stock Gopher v0.57.2 SHA256 801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da from approved prior Actions recovery 47931569125; version and F6 observed. Stella 6.7.1 SHA e1f89b28a26528214f4288498811e1356459ad55498e1e0e00925e876515cee0, actual two critical cases both 262. Stella7 not run. Exact native IRP6 source recovered from earlier C9 source archive plus 14 IRP6 overlays. Two local builds per selected/control in separate output directories and separate Actions checkout both reproduce expected SHA256. All ROMs F6 NTSC 16384 bytes:

| BZ | SHA256 |
|---|---|
| 0 / IRP6 | 14653351c5b83836d728acb2b25a4b033e66c84edbf5a0872be7a8c8e693b191 |
| 1 | 5ef0c256f68d61a602b45c420c788e7fa0949f9ac57b3184fa301b758c1fa9d8 |
| 2 | 57b7959eaf50815facb9667bfd9698b7cfb94a69af84a1acae7ace3ed7254580 |
| 3 | 4fcdec1cc86286d922641de69879245047eafef04df2fc07024a671c70ef756f |
| 4 | 78043efbbcf4675b6d96a33639f30c2b155e0a048a795842ed0aaf1a032af3ff |
| 5 | 9f72ddc36fc13c00c912936dd419a97f87448c17043999f61aa55e1589b8bf2c |

BZ0 exact IRP6, not C9. Bank byte diff IRP6→BZ4 [0,1,482,0]. ORG gaps [190,224,105,190]→[190,224,134,190]; allocation observation only. RIOT128 existing scratch reuse, static stack 8 bytes conditional, actual dynamic replay 1200 frames min SP F9/6 bytes observed; debugger transport ended with SIGKILL after completed test, recorded, not product failure. No universal arbitrary-state alias/WCET or full per-scanline theorem.

## Actual natural controller-only visibility — stock emulator
Predeclared thresholds in ACCEPTANCE.md. Three cold fixed-input comparisons, 900/900/1200 frames, seeds 0/1/2, 3000 each including 3 startup 35-line frames and 2997 regular262 each. Read-only RAM for identity and masks, actual RGB, no POKE, no synthesized visibility. Changed AI trajectories naturally change denominator and encounters. No partial masks in these three runs. All-four denominator only frames with four alive. Near = Chebyshev <=16.

| Metric | IRP6 | BZ4 |
|---|---:|---:|
| Full / live exposures | 7974/9234 (86.35%) | 10041/10050 (99.91%) |
| Absent | 1260 | 9 |
| Pair conflicts / opportunities | 2291/13193 | 10/14576 |
| Near absent / near exposures | 47/159 | 0/246 |
| Max consecutive absence | 3 | 1 |
| All-four full / all-four alive frames | 1153/2108 | 2270/2279 |
| Moved / measured move opportunity | 1842/2255 | 1956/2698 |
| Moves toward player | 1083 | 1439 |
| Exits / kills / pickups / deaths | 3/10/3/2 | 0/3/0/3 |

All living complete every active frame in seed1 and seed2 BZ4; no wall/teleport/new extra-white observed. Same input is not adaptive to changed AI, so no exits in fixed sequence is a genuine difficulty observation rather than proof of unplayability. More near exposures, pursuit toward player, deaths; no artificial harmless behavior. No general human fairness claim.

## Separate natural adaptive stock RGB comparison and matched AV
Same key-blind nearest Chebyshev controller policy, menu wait97, seed1, requested 4200 frames (actual 4202 vs4200 due policy step grouping). Neither run writes RAM; policy reads public-equivalent logical positions, not key carrier or RNG. This is automation, not human play. Actual complete masks from separate stock Gopher execution. Both traverse all four rooms and multiple difficulty tiers; no claim every map-tier Cartesian combination tested. No wall violations, teleport or extra white. Distinct trajectories expected.

| Metric | IRP6 | BZ4 |
|---|---:|---:|
| Full / living | 6791/7834 (86.68%) | 7530/7642 (98.53%) |
| Absent / partial | 1043/0 | 111/1 |
| Near absent / near exposures | 30/317 | 9/461 |
| Pair conflicts / opportunities | 1318/8677 | 34/8411 |
| All-four full / four living frames | 543/1106 | 966/991 |
| Max absence per ID | 1,4,3,1 | 1,2,2,0 |
| Moved / opportunities | 1559/2700 | 1521/2719 |
| Toward | 1071 | 1129 |
| Exits / deaths / restarts | 13/1/0 | 13/3/1 |
| Final score / lives | 300/2 | 0/3 |
| Regular262 / startup35 | 4201/1 | 4199/1 |

This supports a material natural visibility improvement, not merely synthetic masks. Increased difficulty is real: BZ4 game-over/restart and final score0; same adaptive policy still succeeds in 13 physical exits; human difficulty/fairness requires user audition. Video paired Actions run https://github.com/Odourman/let-me-out/actions/runs/48141204244, both jobs SUCCESS, exact native hashes verified, original observation-only Gopher v0.57.2 source and per-frame flush capture; fresh AV runs match stock adaptive outcome counts. Original artifacts SHA256 e06a9ef32b2e9ab0ad1cce524ef3b9257e63e92ca04dfa2c3dd3a0a5db803453 (IRP6), 10ab663de02c5c3d4de4935c96540381ba054a3fac76c21bc2bbe5cfef0456b1 (BZ4), downloaded and verified. PCM native mono 31469 Hz, samples 2201324 vs2200276, hashes 8ac55fc7f230cb7255c5175de5f34accead292a6513f0eeb2f838c8e25f42bd2 and 4fead53e64fe40a334c3688bc829e1a3cffedcd88dc73ae8123fabc0e58afb12. MP4 H264/AAC durations 69.953/69.919s, encoded frames4192/4190, same execution audio, startup excluded and ordinary final mux trim, no temporal smoothing. Original raw PCM and frame records retained.

## Regression and timing
Fresh BZ4 2194/2194 graphics frames 262. Compare archived exact IRP6 developer captures: edge720, broad768, death288 all actual RGB hashes identical; held phase sweeps360/360 identical; 58 consecutive controller-history frames from synthetic entry (17 exact/41 changed trajectories), all protected yellow/brown/gold/red/HUD coordinate hashes identical and no increased extra white in all2194. Artificial forced conflict including dying actor4190 retains max11; not cured by movement prevention when held static. Prior IRP6 661 matched timing and independent continuation96 control raw records reused, BZ4 all freshly executed. Fresh control subset 24 also captured. No raster/expiry failure. Minima CPU cycles, not universal WCET:

| Timing | frames | IRP6 overscan/tail | BZ4 overscan/tail | cache class changes |
|---|---:|---|---|---|
| Drop120 pairs | 240 |117/23|284/22|50 up, 0 down|
| Launch75 pairs |150|261/23|342/24|20 up,0 down|
| Directed/W001–W013 |72|93/22|255/22|42 up,0 down|
| XI39 incl four failures |39|652/22|810/22|1 up,0 down|
| Key-off stress |160|1406/22|1406/22|0|
| Independent continuations |96|117/22|284/22|9 up,6 down raw|

Raw 6 down in continuations are steps4/5 of three changed trajectories: IRP6 shot active, BZ4 shot inactive before sampled phase after earlier actual hit of a different enemy; zero cache when no active projectile is not comparable cache degradation. See before/after raw records. No equivalent active-shot cache-class degradation observed in 757 measured rows; not universal equivalence. Drop tail 23→22 (one-cycle decrease; above C9 minimum9), other listed margins met. 108 actual bank-aware phase profiles all262: combined FPrep→WaitBlank path 67 cheaper,21 equal,20 costlier, delta -456..+700 cycles; includes cache and positioning; no blanket speedup. Old timer guards and shifted compute schedule reduce worst observed drop pressure; no guarantee arbitrary state. No new exhaustive timer-boundary suite beyond these fixtures. No entire independent audit.

Fresh extended developer tests reused original independent scripts: 498 fixture frames incl160 physical exits,160 pickup +160 repeat ignored,44 bonus thresholds,8 kills,4 death rollbacks, cap/high-life and console reset. 24 HUD RGB cases,137 TIA observations, two Stella6.7.1 critical reentry cases passed. Inherited HUD100+ limitation unchanged. Original random forms/key ownership logic unchanged; no fresh exhaustive PRNG distribution test. Actual natural wall checks, score pixel audits, original graphics masks, both video banks exact. Earlier failed harness relative paths retained and corrected (no frames initially); not product failures.

## Disposition
Recommend BZ4 as materially improved playable experimental candidate, not promotion: DEVELOPER_PASS_WITH_LIMITATIONS. Required human audition/independent delta verification, in particular changed difficulty, near approach behavior and cache-first phase tails. No human, physical Atari, universal timing/RIOT proof, all map-tier combinations, or exact Berzerk algorithm verified. C9 and IRP6 preserved. Technical choices: exact-band strict separation with bounded horizontal alternatives, legal spawn Y adjustment, cache-first scheduling and no lane locks; no user creative change beyond authorized route/spawn scope. Archive actual code, BINs, listings, all variants and negative results, logs, fixture input and reference records, original PCM and videos, manifests. See REPRODUCE.md and SHA256SUMS.txt. No production merge, PAL, mapper, release, or G5 closure.
