# LET ME OUT! RC1 — designation and final acceptance protocol

2026-12-13 | MAIN XIX

**RC1_AUTHORIZED / RETAIN_XVI_HUD / NO_PRODUCT_CHANGES / HUMAN_AND_HARDWARE_ACCEPTANCE_PENDING.**

User authorization (2026-12-13): "Jag godkänner att exakt fryst XVI-HUD utses till LET ME OUT! RC1 utan några produktändringar. Fortsätt med RC1-paketering och förbered slutligt spel- och hårdvarugodkännande."

## Immutable identity

- Source: b706c9bc28843dd4cf65f2ee73831c07b9f1c3c4
- ROM: LET-ME-OUT-RC1-NTSC.bin, 16384 bytes, F6/NTSC
- SHA-256: e22b375c3a0b8d3776c94f080436dc1a918cefdf077988df405fd47a5fea5390
- Frozen build settings: LMO_B_GEOMETRY=1 LMO_AVHUD=1 LMO_AVSOUND=0 --bz 4 --xv 5
- [RC1 Drive folder](https://drive.google.com/drive/folders/1C4JfIn8LawmngSFfHHGvnUHNXg33RgYr)
- [RC1 ROM](https://drive.google.com/file/d/1V-mv-XThXeS0_MhiB9QXO7ptKGlmkzJI/view)
- [Independent report](https://github.com/Odourman/let-me-out/blob/9b0c58df490ab7e4e0a94f3d03ed3e4eca4d6f3a/verification/xvi-final-20261213/REPORT.md)
- [MAIN final verification receipt](https://github.com/Odourman/let-me-out/issues/31#issuecomment-7670799577)
- [RC1 copy of independent evidence](https://drive.google.com/file/d/1Uy-aoh1G0otVs5CipkuXBXsoUuV0UP7i/view)

MAIN checked actual existing XVI-HUD bytes, two independent archived builds, all 174 verification manifest entries and CRC, and locally created RC1 byte-identical copy. Drive RC1 copy metadata SHA/size/parent match original; report and evidence copies also SHA/parent match. Local user-download package LET-ME-OUT-RC1-PACKAGE.zip: 560745 bytes, SHA-256 f0cb281d7586a2540d11d4c79849f1727a938eed38261f79a00e605218770930; six entries, CRC and five payload SHA entries pass; contains ROM, README, test protocol, report, untouched verification ZIP, manifest. ZIP is a local chat delivery, not claimed uploaded to Drive. Drive contains separate ROM, verification ZIP and report; this document is the permanent test protocol. No new build, emulator run or product edits during packaging.

Final verification PASS WITH LIMITATIONS: remaining3 unforced and natural initial INTIM17/18 not established; two forced comparator cases 263 lines, not demonstrated legal-state failure; 6-byte modeled stack, no exhaustive F8 dynamic trace; background phase differences 69/204, previous PCM reused; extra-life threshold tested with prepared states. No new demonstrated product-blocking defect.

## Human gameplay acceptance — NOT_RUN

Use the exact RC1 with normal controller input; no debugger or injected state. Record date, tester, hash, environment, time, maps, high score, failures. Suggested 20–30 minutes, multiple games, not a mandatory duration. Mark PASS / FAIL / NOT_RUN individually.

| ID | Check | Result |
|---|---|---|
| A1 | Cold boot, FIRE START, HUD, joystick responsiveness | |
| A2 | Movement, walls, shooting and collisions | |
| A3 | Five enemies at room start, pursuit, evasion, death animations, readability | |
| A4 | Key carrier, dropped key, pickup, locked/unlocked door, physical exit | |
| A5 | Four rooms A–D and continued progression | |
| A6 | Scoring, lives, Game Over SCORE/BEST and restart | |
| A7 | Extra life at 500 threshold if reached naturally; otherwise NOT_RUN | |
| A8 | Sound, visibility, pacing, difficulty and overall human assessment | |

Limited flicker, existing audio priority and tactical wall evasion already accepted. Human gameplay approval: PASS / FAIL / NOT_RUN; user decision and comment required.

## Physical Atari 2600 acceptance — NOT_RUN

Record model/revision, region, cart/flashcart and firmware, video/TV, controller, actual duration, ROM hash, rooms, score, observations. Use real Atari 2600 hardware with NTSC and 16KiB F6 support. Follow cartridge instructions. A software-emulated mini console is not physical TIA/RIOT evidence; PAL test is separately scoped, not NTSC substitute. Suggested 30 minutes of continuous normal gameplay, record actual coverage.

| ID | Check | Result |
|---|---|---|
| B1 | Repeated cold boots, stable start menu | |
| B2 | No recurring vertical roll, sync loss or blank display | |
| B3 | All joystick directions and fire, including near walls | |
| B4 | Key, door and all four room transitions | |
| B5 | Concurrent NPCs, shots and collisions; no freeze or unexpected reset | |
| B6 | HUD, menu transitions, Game Over SCORE/BEST, restart | |
| B7 | Audio and colours on actual hardware/video chain | |
| B8 | Sustained normal play, record time and coverage | |

Physical hardware approval: PASS / FAIL / NOT_RUN. Record failure reproduction, machine, firmware, room, score/lives, input and video/photo if possible. Do not repair or mutate RC1. MAIN assesses concrete defects before any separately authorized implementation.

## Gate

RC1 designation is authorized, not a public release or final product acceptance. Human and hardware gates are separate; PRODUCT_APPROVAL_BLOCKED / G5_FORMAL_OPEN remain until resolved. No merge, release, mapper/PAL change, tag or new development authorization. Original XVI-HUD and all frozen evidence retained.
