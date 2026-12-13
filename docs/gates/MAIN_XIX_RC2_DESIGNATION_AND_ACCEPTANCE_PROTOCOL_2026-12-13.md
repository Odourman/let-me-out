# LET ME OUT! RC2 — designation and final acceptance protocol
2026-12-13 | MAIN XIX
**RC2_AUTHORIZED / RETAIN_XVII_SCORE_FLOOR / NO_PRODUCT_CHANGES / HUMAN_AND_HARDWARE_ACCEPTANCE_PENDING.**

User authorization: "Jag godkänner att exakt fryst XVII-SCORE-FLOOR utses till LET ME OUT! RC2 utan produktändringar. Genomför RC2-paketering och förbered slutligt acceptanstest."

## Frozen identity and package
- Source 9074f9e81d8625890ae10ee78f0d5ce0baca6c7e, ROM SHA256 0f9a522ae3d6afbd1b65cf41cf29e395a7a3c165777fcd1285ce711c8eedfd23, F6 NTSC 16384B.
- Build settings LMO_B_GEOMETRY=1 LMO_AVHUD=1 LMO_AVSOUND=0 --bz 4 --xv 5, SCOREFLOOR=1.
- [RC2 ROM](https://drive.google.com/file/d/19rpxJ4LNZAdlaW0pmobvV2QUcQ4oyh6X/view) · [RC2 folder](https://drive.google.com/drive/folders/1L2WoqdqqLdoaWK3bY0GoFoH-UJBQ59DS) · [RC2 gameplay](https://drive.google.com/file/d/1cJTffq47S7rHfsEXaVoBmev6EodHGwN7/view).
- [Independent report](https://github.com/Odourman/let-me-out/blob/52bbedf81fba0eba785f280dd6a9ee7326b10e0a/verification/xvii-score-floor-independent-20261213/REPORT.md) · [RC2 evidence copy](https://drive.google.com/file/d/1v_KyAWOhlOq9drkBNk-pmwJJ_BNCZKZW/view) · [MAIN acceptance](https://github.com/Odourman/let-me-out/issues/31#issuecomment-7673364856).
- RC1 remains immutable rollback, SHA e22b375c3a0b8d3776c94f080436dc1a918cefdf077988df405fd47a5fea5390, failed human score acceptance preserved.
- MAIN rehashed actual existing XVII and RC1 BINs, independent evidence ZIP (2076509B, SHA bad9aec0a9b2172919b25ba080944c99feafb2fb5e387277deded6087ce8c1a7), CRC576/576, manifest575/575, candidate twins and RC1/off builds exact. Local RC2 BIN equals XVII bytes. Separate Drive copies verified metadata SHA/size/parent; report SHA 3d50a3d3b3417621a870b9ae2b565316b98c7430841c527ef8145cec148574d7 and video SHA d223d9555aae8c43c819a6b66930ea6ad09f53f748c0f68089cc72aae6354bdf unchanged. Local chat package LET-ME-OUT-RC2-PACKAGE.zip 3526360B SHA 9b9d449b4876f55961f86679f58a6802242529d9026116db0027e1280367dc7d; 7 entries CRC, 6 payload SHA pass. Contains ROM, README, test protocol, report, untouched verification ZIP, gameplay and manifest. Local chat delivery, not claimed uploaded to Drive. Drive contains separate ROM/video/verification ZIP/report; this document is the permanent protocol. No new build, emulator run or product edits.
- Prior XVII_INDEPENDENT_DELTA_PASS_WITH_LIMITATIONS unchanged. Residual natural remaining3/initial17/18 timer reachability, historical forced RC1 263-line negative, sampled RAM/stack/raster scope, prepared rather than naturally reached extralife, pickup writes 73 CPU cycles earlier and PCM nonidentity (no demonstrated cue loss), archived build snapshots with Git blob checks. No new demonstrated product blocker.

## Testmetadata
Use exact RC2 normal joystick, no debugger or RAM injection. Record date/tester, checked hash, emulator/version if used, actual physical model/revision/region, cartridge/firmware, TV/video connection, controller, duration, room coverage and high score. Suggested 20–30 min human gameplay and about 30 min on physical hardware, not mandatory fixed duration. Mark PASS/FAIL/NOT_RUN individually; unachieved natural events are NOT_RUN. RC1 reported physical pass is historical only.

## A. Human gameplay acceptance — NOT_RUN
- A1 Kallstart, FIRE START, HUD, styrning, skott och väggkollisioner.
- A2 Androider, AI, animation, läsbarhet, nyckelbärare, låst/öppen dörr och fysisk passage; alla fyra rum om de nås.
- A3 Vid 0 poäng: skjut flera androider, ta nyckel. HUD skall öka med 120 vid faktiskt upptag (minus en eventuell samtidig korrekt kill); tidigare avdrag skall inte kvittas. Vid fyra kills före nyckeln och startpoäng 0: 0 -> 120 -> 240 efter utgång.
- A4 Vid positiv poäng: kill drar 60 med golv 0. Vid nyckel/utgång läggs 120 per händelse till, med max 65535. Om en gräns inte nås naturligt noteras det. Inget dubbelpris vid unlock eller upprepade händelser.
- A5 Död före utgång återställer ingångspoängen, även om HUD därmed ökar. BEST grundas på permanent poäng. Game Over SCORE/BEST och omstart fungerar.
- A6 Extraliv vid varje ny permanent 500-poängsgräns (500,1000,1500,...), ej upprepade awards. Testa om naturligt nått, annars NOT_RUN.
- A7 Ljud, musik, färger, flimmer, speltempo, svårighetsgrad och helhetsupplevelse. Särskilt nyckelljudet efter upptag.

Human acceptance PASS/FAIL/NOT_RUN and user comments including uncovered checks.

## B. Physical Atari 2600 acceptance — NOT_RUN
Use real NTSC hardware with F6/16KiB compatible cartridge/flashcart, follow hardware instructions. Emulated mini console not physical TIA/RIOT evidence; PAL separate scope.
- B1 Kallstart flera gånger och stabil startmeny.
- B2 Stabil bild, ingen återkommande vertikal rullning, svart skärm eller syncförlust.
- B3 Joystick, fire, väggar, kollisioner, nyckel och rumspassager.
- B4 Korrigerad poänglogik på fysisk konsol, särskilt noll -> nyckel +120 -> utgång +120 utan skuld.
- B5 Samtidiga fiender/skott, inga oväntade låsningar eller omstarter.
- B6 HUD, dödsrollback, Game Over SCORE/BEST och omstart.
- B7 Faktiskt ljud och färger, inklusive nyckeleffekt.
- B8 Längre sammanhängande normalt spel, dokumentera faktisk tid och rumstäckning.

Physical acceptance PASS/FAIL/NOT_RUN and comments including uncovered checks.

## Gate
For FAIL record room, score before/after, lives, input/event sequence, machine, firmware, video/photo if possible. No repair or mutation of RC2 without new explicit authorization. MAIN assesses concrete defects. Human and physical acceptance remain separate; no automatic release, no G5 closure. PRODUCT_APPROVAL_BLOCKED / G5_FORMAL_OPEN. No merge, tag, public release, mapper/PAL change or new development authorization.
