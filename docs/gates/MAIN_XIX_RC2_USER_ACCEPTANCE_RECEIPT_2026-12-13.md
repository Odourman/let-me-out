# LET ME OUT! RC2 — final user acceptance receipt
2026-12-13 | MAIN XIX
**RC2_USER_ACCEPTANCE_PASS / HUMAN_7_OF_7_PASS / PHYSICAL_USER_REPORTED_8_OF_8_PASS / RELEASE_DECISION_PENDING.**

User submitted the completed RC2 acceptance checklist in response to the official protocol and stated: "Det är bra nu! Best poäng jag fick var 1500". This is positive human acceptance of the exact designated RC2, including the formerly rejected score behavior. Reported high score 1500 (user report, not independently observed). All 15 checklist entries PASS. No remaining issue reported.

## Identity and authority
- RC2 designation: https://github.com/Odourman/let-me-out/issues/31#issuecomment-7673463030
- Protocol: https://github.com/Odourman/let-me-out/blob/b30f933d8b4221196bd2d32f1f57485f7e94fe57/docs/gates/MAIN_XIX_RC2_DESIGNATION_AND_ACCEPTANCE_PROTOCOL_2026-12-13.md
- Source 9074f9e81d8625890ae10ee78f0d5ce0baca6c7e, ROM SHA256 0f9a522ae3d6afbd1b65cf41cf29e395a7a3c165777fcd1285ce711c8eedfd23, 16384B F6 NTSC. Official Drive ROM https://drive.google.com/file/d/19rpxJ4LNZAdlaW0pmobvV2QUcQ4oyh6X/view metadata checked again; size/hash/parent match designation.
- Independent delta qualification PASS WITH LIMITATIONS accepted in https://github.com/Odourman/let-me-out/issues/31#issuecomment-7673364856. Historical RC1 score FAIL preserved; RC2 supersedes for user audition.

## Actual submitted results (Swedish)
| Mänskligt spelgodkännande | Resultat |
|---|---|
| Startmeny, HUD, styrning och skott | PASS |
| Androider, AI, kollisioner och rumspassager | PASS |
| Verkligt nollgolv utan dold skuld | PASS |
| Korrekta belöningar för nyckel och utgång | PASS |
| Dödsrollback, BEST, Game Over och omstart | PASS |
| Extraliv vid permanenta 500-poängsgränser | PASS |
| Grafik, ljud, tempo och spelglädje | PASS |

| Fysisk Atari 2600 (user report) | Resultat |
|---|---|
| Fungerande kallstart | PASS |
| Stabil bild och bildsynkronisering | PASS |
| Joystick, skott och rumspassager | PASS |
| Korrekt poängsystem på fysisk konsol | PASS |
| Samtidiga fiender och projektiler | PASS |
| HUD, Game Over och omstart | PASS |
| Ljud och färger | PASS |
| Längre sammanhängande spel utan låsning | PASS |

## Evidence boundary and recommendation
Human acceptance accepted as user-reported PASS; physical checklist recorded as user-reported PASS, not independently instrumented hardware qualification. Actual model/revision, region, cart/firmware, video chain, controller, duration, room coverage and hash of the tested file were not supplied. User did not distinguish whether the 1500 score was reached on emulator or physical console; do not infer exact bonus sequence or hardware-specific evidence from that score alone. Official RC2 hash is confirmed, not the tested copy's hash. No new ROM build/emulator/hardware run by MAIN. Previous technical limitations remain unchanged. No new blocker reported. Recommend retaining exact RC2 as final NTSC release candidate without further development or duplicate verification. Formal product approval, G5 closure, merge/tag/public release require separate explicit authorization and applicable gate reconciliation; no automatic promotion. RC1 and all historical records retained. No product edits or release performed.
