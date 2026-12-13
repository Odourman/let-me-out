# LET ME OUT! 1.0 NTSC — final product approval and release review
2026-12-13 | MAIN XIX
**PRODUCT_APPROVED_1_0_NTSC / EXACT_RC2_RETAINED / G5_REVISED_RELEASE_SCOPE_CLOSED_WITH_LIMITATIONS / RELEASE_PACKAGING_AUTHORIZED.**

User explicitly stated: "Jag godkänner exakt fryst LET ME OUT! RC2 som slutlig LET ME OUT! 1.0 NTSC. Genomför formell slutgranskning och releasepaketering utan produktändringar. Bevara samtliga historiska versioner och verifieringsresultat."

## 1. Final identity
- Product LET ME OUT! 1.0 NTSC; standard F6, four 4096-byte banks, 16384 bytes.
- Exact implementation commit 9074f9e81d8625890ae10ee78f0d5ce0baca6c7e. Build settings LMO_B_GEOMETRY=1 LMO_AVHUD=1 LMO_AVSOUND=0 --bz 4 --xv 5, SCOREFLOOR=1.
- SHA-256 0f9a522ae3d6afbd1b65cf41cf29e395a7a3c165777fcd1285ce711c8eedfd23.
- Bank SHA-256:
  - 0: 020d232690557e1199cff61eb3cb81434a7c067fd86319a5b8328283fa49bf91
  - 1: b3fda6b9575a07f5657808069db8d390162316563759b26248997c6053e63393
  - 2: c9af849544841283425fa19b02e5a62f006fc0b884daab0d03c2db0a6666c479
  - 3: 7e71376c15e66684ec9180cae9c3be25239b4f1a53e52db72422c7e911cd6e1f
- Official [1.0 ROM](https://drive.google.com/file/d/1e8clXnlUhZIvDA2RLchRhqxVgmXinE29/view), [1.0 folder](https://drive.google.com/drive/folders/167xNgr_lViKU14ehkqSXnBBmxsXHfu0B), [gameplay](https://drive.google.com/file/d/1OBN1yc2Ozb5UBR0Si--yVfl0sL6bKN5M/view).
- The actual downloaded 1.0 copy, RC2 and XVII-SCORE-FLOOR are byte-identical; zero product bytes changed. RC1 immutable rollback SHA e22b375c3a0b8d3776c94f080436dc1a918cefdf077988df405fd47a5fea5390; bankdiff RC1 to 1.0 [0,21,224,0]. RC1 failure remains recorded.
- New Drive copies (ROM, video, independent report, evidence) checked SHA/size/parent; same originals preserved. Gameplay SHA d223d9555aae8c43c819a6b66930ea6ad09f53f748c0f68089cc72aae6354bdf.

## 2. Formal disposition and authority reconciliation
AGENTS.md, current work queue, G5 authorization boundary, explicit count decision, signed-debt supersession and final acceptance reviewed. The historical five-enemy G5 target was expressly superseded on 2026-12-03 by the user's decision to remove one enemy, recorded at https://github.com/Odourman/let-me-out/issues/31#issuecomment-7383520766. The 1.0 product has four independent androids plus player; no five-enemy technical PASS is inferred. Historical tests, negative results, old designs and all branches remain intact. Later accepted B-map geometry, limited flicker, wall evasion, sound priority and optional keyhole polish remain within the approved frozen product. No new creative decision or technical waiver beyond this user's explicit acceptance of RC2 as final.
The latest score authorization https://github.com/Odourman/let-me-out/issues/31#issuecomment-7672134334 sets -60 per accepted kill with a true zero floor, +120 actual key pickup, +120 physical exit, cap65535 without debt/overflow credit, death rollback, committed BEST and unchanged permanent every500 life gates. Earlier contradictory rules are historical. The formerly failed RC1 user score acceptance is resolved by the actual XVII delta and final user acceptance.
Close the release decision for the revised, user-approved 1.0 NTSC scope with disclosed limitations. This is administrative product closure of the superseding scope, **not** a retroactive PASS of the original five-NPC G5 technical test or a universal hardware/timing proof. No future G6/F12, PAL, mapper, extra development or new design work is authorized.

## 3. Final technical receipt
Previous independent exact-RC1 qualification and separate XVII delta accepted at https://github.com/Odourman/let-me-out/issues/31#issuecomment-7673364856. Immutable [XVII independent report](https://github.com/Odourman/let-me-out/blob/52bbedf81fba0eba785f280dd6a9ee7326b10e0a/verification/xvii-score-floor-independent-20261213/REPORT.md), [independent evidence](https://drive.google.com/file/d/1oWVGkSRqLvXhZCLFmV2IB4ABqS0-MEFb/view). Actual ZIP 2076509B SHA bad9aec0a9b2172919b25ba080944c99feafb2fb5e387277deded6087ce8c1a7; CRC576/576 and manifest575/575 rechecked. Candidate twin builds and old RC1/original+off builds exactly match respective frozen ROMs. RC2 package CRC7/7 and manifest6/6 rechecked. No fresh native build/emulation required for identical bytes; none claimed.
- Independent verdict PASS_WITH_LIMITATIONS, not universal PASS. Actual-opcode model 262144 routine invocations, 7536640 event transitions, 8650752 gate combinations; 187 native score events and 165 native HUD checks, 32 menu cases; all eight previously negative score witnesses corrected on actual matched cold replay. MAIN's prior receipt reran the supplied model, not an independent hardware run.
- Measured limits 262 regular scanlines, visible gameplay WSYNC max74 and HUD/menu75, min overscan229/tail22, RIOT128 including stack, refined six-byte stack model with sampled observations. 42 cache probes, 236 matched audio rows; preserved inherited test scope.
- Residual natural remaining3/initial17/18 timer reachability, historical forced RC1 overrun, sampled RAM/stack/raster and visibility (not universal), archive-source build provenance, no new natural extralife reached in verifier replay. Earlier audio write by73 CPU cycles and PCM nonidentity with no demonstrated cue loss; no claim bit identity or inaudibility. Human final acceptance now includes sound and extralife behavior.

## 4. Final user acceptance
Immutable record https://github.com/Odourman/let-me-out/blob/54e0824aba61ef11e06af47b6eeccf32c2cfd310/docs/gates/MAIN_XIX_RC2_USER_ACCEPTANCE_RECEIPT_2026-12-13.md and Issue receipt https://github.com/Odourman/let-me-out/issues/31#issuecomment-7674033460.
Human 7/7 PASS; physical console checklist 8/8 PASS as **user-reported**; 15/15 total. User reported best 1500, no remaining defect. Model/revision/region/cart/firmware/video/controller/duration/coverage/tested file hash not supplied; exact platform for 1500 score unspecified. Not an independently instrumented hardware qualification; official ROM identity is confirmed, user's tested-copy hash is not. Release approval is the user's explicit final acceptance notwithstanding these documented evidence boundaries.

## 5. Packaging and historical preservation
Final 1.0 release ROM and supporting files separate copies in new Drive folder; RC1/RC2/XVII and prior Git/Drive archives and all verification failures remain untouched. Complete downloadable release package prepared in chat; package publication details recorded in MAIN issue receipt. GitHub documents only: no product-source modification, merge, tag, public GitHub Release, change of repository visibility or public distribution. This user's release-packaging order does not require public publication. No license terms invented. No further specialist work or test campaign ordered absent a concrete newly demonstrated defect.
