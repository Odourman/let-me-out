# LET ME OUT! — VERIFICATION II — F4.6.6 D — Bounded independent final technical completion

Date: **2026-12-06**. **Final disposition: VERIFICATION_PASS_WITH_LIMITATIONS** (bounded emulator-based technical verification; not a user/hardware sign-off, ROM release, PR merge or formal G5 closure).

## Authority and preserved identity

- MAIN XV follow-up: https://github.com/Odourman/let-me-out/issues/31#issuecomment-7463859643 ; initial order: https://github.com/Odourman/let-me-out/issues/31#issuecomment-7462780610 .
- Official product **F4.6.6 D**, production commit `80dcab4d0767a4c648dee20998db0fd9e0290d3c`, native build source `8d36cd4ecfaba3066f1e1d92be0ec021758bb6ce`, exactly **16,384-byte NTSC F6**.
- Frozen ROM SHA256 **`c0e7e27c2ed8aacceac49d2e88a695027afb6ee0483f5e64ea76f31cfdf6a3b9`**. Both native builds and all four 4KiB banks confirmed in accepted previous independent partial; no ROM/source modification this continuation.
- Prior verifier branch checkpoint `0146406f16490d50b07d2d37ec214bdd2873598d`. All new work only independent scripts, evidence and reports.
- Latest F46 trial authority: four white independently formed androids; 20/30/40 chase cadence/tier speed; independent carrier 1/4; first extra life 500 then 1000, 45 per survivor at successful physical exit; no reward until committed passage. Older five-NPC scoring design is historical, not automatically a failure criterion for scoped F46 trial. No REWARD/LATE36/COMBINED integration.

## Toolchain and qualification

- Shared official ATARI2600 TOOLCHAIN ZIP restored from https://drive.google.com/drive/folders/1Kk5e-WePyS9Abz8On0nRBGpcWVuBvh4F and internal SHA manifest. The common `atari2600-x11-bootstrap.sh` qualified actual ImageMagick X11 and original toolchain **SMOKE_PASS** (new local log `results/smoke-f466d.log`, unchanged kit).
- For all gameplay and timing, explicitly stock Gopher2600 v0.57.2 binary SHA `801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da`, not older toolchain Gopher v0.55. Actual Stella 6.7.1/7.0 independent previous W012/W013 D262 vs B263 controls retained. New timing cases predominantly in stock Gopher 0.57.2; **do not claim a new dual-Stella replay for every witness**.
- Sources, exact fixtures and complete captured raw resulting records in the companion completion ZIP; prior archived 93-entry evidence ZIP is retained unchanged at https://drive.google.com/file/d/1wcElHgt7ML3wMn45ekBOn9jYFQxZpdyi/view ; the accepted prior 22-job campaign's 264,000 raw frame records were not regenerated.

## Reused independent verification baseline (not newly counted)

- Previous complete report: https://github.com/Odourman/let-me-out/blob/0146406f16490d50b07d2d37ec214bdd2873598d/verification/f466d-independent-20261206/FINAL_REPORT_TO_MAIN_XV.md .
- Two local + two CI native DASM builds byte-identical to frozen official ROM and four individual bank files.
- **185,150 distinct active gameplay frames after within-campaign dedup** according to MAIN's actual independently recomputed 264,000 archived rows; 0 non-262 regular raster, 22 first startup frames 35 lines; first verifier erroneously cited all 252,702 active frames as though independent, corrected here. Six duplicated sessions; maximum natural difficulty tier1, zero points across baseline 22 sessions. Valid previous **116/116** directed score/exit/direction/locked-door cases; **8/8** clean cold-start directional joystick; W012/W013 old-B negative and frozen-D positive in Stella 6.7.1 and 7.0. Prior 300.373-second genuine exact-D TIA-source video reused, not a new verification recording.

## New independent timing witness closure

All captures use actual stock-emulator instruction/bank observations and physical controller pins. For directed entry conditions, the exact 120-byte gameplay RAM is initialized from frozen specialist **stimulus** while actual raster/state are **independently observed**. Such tests are synthetic-entry, not natural 1000-frame histories; preserved raw `results/timing-*.json` documents each 120-byte pre/post and joystick register.

- **W001–W013 and hot-129, hot-8976, hot-13459, hot-18269:** **17/17 PASS**, all complete frames **262**. W010/W011 additionally completed three ordered updates, each 262. W012/013 also independently observed in previous two Stella versions with B old negative controls.
- **R466-17-3:** 262; physical Overscan+109, FrameTail+26.
- **P7-near-399:** 262; physical Overscan+112, FrameTail+29.
- **Natural-derived extremes:** wait-59 cycles to timer zero with 262 (separate from physical tail); over-182 physical cycles, 262; tail-22 physical, 262. Former 182-sample is not universal minimum.
- **New natural chaos seed99119081 index9620:** reentered exact saved 120-byte RAM from prior frame9619 and physical DOWN+RIGHT with Fire released; measured **physical Overscan+181, FrameTail+26 and 262 scanlines**. This 1-cycle lower observed minimum is independently reproduced and harmless in this specific raster. Does not assert cold-start full-9620-frame replay in continuation.
- **45/45 cache/stage inputs:** first-Gameplay packed high-bit classes **0:8, 1:8, 2:8, 3:21**, all 262, smallest physical Overscan 313. Existing normal code cache invalidation reviewed against fixed registers; these positive cases do not prove all corrupt-cache histories.
- **Real INTIM continuation CMP#16:** actual Gopher CPU and RIOT (no direct CPU/INTIM injection): INTIM 18→PC FDAE, 16→FDAE, 15→FDFA, **3/3 PASS**. Separate synthetic CPU-A boundary CMP#18 (18 positive/17 skip) PASS and explicitly labelled CPU-A injected; rejected prior direct-PC experiments remain negative harness evidence.
- In each case physical frame deadline, timer-to-zero and late tail are separate measurements; do **not** substitute nonunderflowing RIOT for a correctly completed 262-frame raster.

## New independent graphics and audiovisual verification

- **24/24 genuine captured RGB door+outer-wall images** (four rooms, top/bottom locked/open, player stand/shot/death) show **0 missing and 0 extra brown pixels** against game-approved independent `DOOR_ROWS` mask and mapped black holes. Each complete raster 262. Both original videobanks covered by rooms 0–3. Existing PACH graphics evidence reviewed but not claimed as new.
- **192/192 genuine rendered white android sprite mask images** compared against current *approved* `aggression_gait.json` with `animation_polish_v3.json` overriding large-man gait in F46. Four individually selectable shapes × four maps × 12 frames, original allowed 8×9 mask positions, **0 mismatch**. Initial failed 128-mask test using outdated static sprite, wrong form field/phase and Y offset is preserved as **invalid verifier oracle**, *not* a game bug. No claim of zero authorized flicker or collision of all occluded NPC combinations.
- **New 137 actual TIA register frame observations:** shotgun shot channel0 `(AUDC,AUDF,AUDV)=(12,14,5)`; pickup `(12,14,6)` preserved when another shot occurs; actual player death `(12,19,8)` preempts, channel1 stops during death; four rooms, visible true ROM events after explicitly labelled state setup; F6/262. `results/audio.json`.
- **Alarm/real joystick trial 114 frames:** shot triggers Hunt and music channel1 progression; PANEL RESET clears Hunt and normal music channel1 resumes, actual `AUDIO` register readback from stock Gopher, no direct sound subroutine injection. `results/alarm.json`. This is not exhaustive every concurrent event or perceptual/human audio assessment.
- Existing exact-D 300.373-second video+native source PCM reused as explicitly authorized; independent earlier full decode and PCM numeric inspection. **No newly captured five-minute sound video**, no non-D image used as game proof.

## New independent gameplay, AI, key and collision cases

- **4/4 carrier-death+key-drop+pickup:** actual shot hits living carrier, exactly 24 death countdown frames, the key is generated at the dead actor's actual x/y in all four rooms, then a real ROM pickup after player reposition, score unchanged until exit. Snapshots synthetic, collisions/death/key real ROM. `results/keydrop.json`.
- **20/20 target/wall priority cases** across four rooms: multiple overlapping real living collision masks give descending actor priority; an intentionally wall-overlaid actor has lower priority than wall. Such wall-overlap starting placements are synthetic stress and not claimed legal natural movement. `results/shot-priority.json`.
- **32/32 real PANEL RESET starting rooms** from menu: four independent actors alive, carrier IDs distribution 0:8/1:7/2:8/3:9; visible sprite forms 0:33/1:31/2:35/3:29 and stable over five frames per instance. finite sample only, not a statistical proof of uniform random generator.
- **16/16 synthetic higher-tier trials**, every room at tier values0/4/8/12: measured 35 frame actor movement distances 12/18/23/23, all moves legal, no 5+ px teleports. This samples 20/30/40 accelerated cadence/hunt, not high-tier natural survival. Initial incorrectly capped movement at 3 px and rejected legitimate 4-px stride; test harness corrected to 4, negative log preserved.
- **One new real controller-only complete room from cold start**: seed91049242/start delay24, 1,139 frames, room1→room0 after key drop at frame978, pickup1008 and real bottom-door joystick passage at1139, tier0→1; score stays0 legitimately, because all androids dead. Independent alternate cold-start1,250 frames in room3 saw real kills and key fall, did not reach pickup/exit before bounded stop. All real frame streams/logs in `results/progression*.json` and inputs. **No naturally earned nonzero score, level2+ or extra life in new agents.** Earlier 80 directed score trials demonstrate 0,45,90,135, extra lives500/1500/2500, score cap65,535 and physical exit.

## Independent static code, bank, RAM and stack qualification

- **Independently authored static CFG program** `tests/independent_stack_cfg.py` parsed the frozen native DASM listings and the exact ROM binary, independently matched **7,360 actual opcode/data bytes, 3,673 instruction starts**, simulated all branch possibilities, all 89 JSR sites, returns, PHA/PLA, reset TXS, F6 bank switch gateways and all compiled DelayN computed jump targets. **6,072 distinct reachable CFG states**, 86/89 JSR reached, four video indirect JMP locations, **no unbalanced stack/returns**, conservative max**8 stack bytes, SP≥$F7** under normal index invariants. Previous new dynamic stress min SP=$F9 (6 bytes). The parity of counts with HEALTH is expected because they model the same frozen bytecode; this is now a separate independent implementation rather than merely trusting HEALTH's report. No claim of general arbitrary-RAM-corruption safety.
- RAM source and HEALTH map cross-checked: 120 normal bytes `$80–$F7` and eight hardware stack bytes `$F8–$FF`; renderer candidate/queue overlays consumed before logic reuse, bounded actor 0–3, physical fifth slot reused for `$9F` shot pre-computation, persistent audio tick and phase regs not free RAM; F6 gateways preserve bank return alignment. This is a bounded **source + directed dynamic** liveness assessment, not exhaustive symbolic liveness proof.
- **Every relevant bank** was byte compared against frozen source (old full independent builds), and the previous 22 active streams recorded nonzero dispatch to all four banks; new independent replay exercised both video bank families; no mapping change.
- **76 CPU cycles per visible scanline / 262 raster**: native critical witnessed states and many exact RGB captures are 262. The source's fixed display kernel and existing specialist detailed trace results were reviewed; no independently proven global WCET for all theoretically reachable instruction histories. This explicit limitation is acceptable for scoped emulator-verification according to MAIN followup, but **not** a proof of arbitrary play without missed scanline. No change to source/toolchain/hardware release authority.

## Failure taxonomy and unresolved limitations

**No confirmed new product-blocking ROM defect** in the independent acceptance classes above. Methodology negatives: incorrect Gopher STICK toggle input from prior checkpoint, wrong sprite reference/form/Y offset in first RGB oracle, invalid direct-PC jump attempts, over-restrictive 3px high-tier test, and inefficient or stuck agent routes. All are preserved; none is silently converted to successful product tests.

**Actual remaining limitations:** no real physical Atari hardware test; no human-controlled usability/difficulty assessment; no natural level2+/extra-life/nonzero-score success by own agents (directed scoring passes); finite randomized carrier/form sampling cannot prove uniform distribution; dense NPC flicker and temporary invisibility collision interactions are not exhaustively replayed; no full simultaneous TIA event-combination test or subjective listening; no universal formal proof of 76-cycle per-line or arbitrary RAM corruption. These **do not erase** the broad bounded technical PASS, but must be visible to MAIN and are not separate user acceptance.

## Disposition and safe next action

**VERIFICATION_PASS_WITH_LIMITATIONS** for the *bounded emulator-based product technical verification of exactly frozen F4.6.6 D*. This upgrades previous checkpoint PARTIAL only in the independently tested technical scope and does **not** release the game. If MAIN requests additional sampling, restrict to a separate human/physical or high-tier gameplay evaluation; do not make a new cutover, game code edit, REWARD/LATE36/COMBINED balance integration, PAL/mapper update, merge, or G5 gate close from this verifier.

**PRODUCT_APPROVAL_BLOCKED** remains MAIN/user authority, **G5_FORMAL_OPEN**, **PHYSICAL_HARDWARE_UNVERIFIED**, **HUMAN_TEST_NOT_RUN**. This verification report is an independent specialist recommendation, not MAIN's formal acceptance.



## Publication / exact evidence access (2026-12-06)

- Verified official-project Google Docs final report: https://docs.google.com/document/d/1ofjF670-LiSlFMjPkT2ZE5q6SaKIpXsW53LXR5yUsZc/edit .
- Full 50 original raw text log and JSON results, bundled into a machine-readable JSON source document with per-file hashes and read back 50/50: https://docs.google.com/document/d/1Lb60oVqdnf49x_XZ1tpyWFN3LWjT4JamaOFOlEBFQSA/edit .
- Portable 18 test and fixture sources bundled and stored in project Drive: https://docs.google.com/document/d/14yUdWNqGAjkRFyDxoEkfGOp5YvtK4UhZFUN3GLCWHrw/edit ; also all 18 as separate GitHub repository files under `verification/f466d-independent-20261206/completion/` at commit `cced82466750a22aef1ef931fb770381601f6daa`.
- Complete local downloadable verifier evidence ZIP, 923 entries/922 verified file manifest entries, 18,146,741 bytes, SHA256 `7b7a7abab68dd57a3e689cc45bca1dd0fa886fc5061b4cd71c047633ed87d355`. Contains actual 24 door and 192 NPC screenshot PNGs, every new raw observation and test, official matching native ROM+ASM/listings, stock emulator, portable scripts and original reentry input fixtures. ZIP integrity and local manifest checked. **This specific ZIP was not uploaded as a binary Drive object;** the text logs, source scripts and full report were published as native Docs in the official folder. Its separate downloadable conversation attachment must not be confused with a Drive binary link.

- Authentic screenshot gallery, created from **40 unchanged actual Gopher v0.57.2 captured 1026×700 screenshots** of the frozen D-ROM, 24 door/wall and 16 sampled NPC forms, all 40 images confirmed on Drive readback: https://docs.google.com/document/d/1ZFOh1oddYOWZSdgOWQjmc07Qj2X7J2D8v8u6pRnMonE/edit . The full additional 176 form screenshots remain in the downloadable local ZIP.
