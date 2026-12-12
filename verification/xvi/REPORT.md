# LET ME OUT! • VERIFICATION II → MAIN XVIII • 2026-12-12

**VERIFICATION_PASS_WITH_LIMITATIONS** for the XVI-HUD presentation delta under [order #31](https://github.com/Odourman/let-me-out/issues/31#issuecomment-7654064878). The lower menu digits are repaired. No new release blocker found in this delta. Preserve B-only as rollback. DEATH is a separate pitch audition. Reject SHOT and BOTH for a reproducible gameplay regression. No game edits, adoption, merge, production promotion, release, hardware approval or G5 closure.

## Identity and independence

Native DASM twice per configuration from b706c9bc28843dd4cf65f2ee73831c07b9f1c3c4 with LMO_B_GEOMETRY=1. All F6 NTSC 16384 bytes. Feature-off reproduces 03f305646026399a9de536a0dcb3a637f083670c. Compared actual separate Drive files for 0,1,3. Developer and previous independent input manifests checked (3126 and 2193 entries). See hashes, source.diff, build directories, verify.log and REPLAY.md. Reused stimuli and frozen reference observations. Fresh execution and independent comparison distinguish delta evidence from historical limits.

|ID|LMO_AVHUD / LMO_AVSOUND|SHA-256|Changed bytes by bank vs 0|
|---|---|---|---|
|0 B-only|0 / 0|afbcb864e7a0dcb017cc60d9c3fbb008687666d60134a9d7d0c76e82b3469149|0/0/0/0|
|1 HUD|1 / 0|e22b375c3a0b8d3776c94f080436dc1a918cefdf077988df405fd47a5fea5390|0/18/0/0|
|2 SHOT|1 / 1|d5fcc63d4b33a5d0c1aa5e9df4dc88641eb2988256cde4ba88cec13680ba0ff3|0/52/23/0|
|3 DEATH|1 / 2|204861e660d8c771157135e229ea395ffe89da7c1ef2aa23f397a5cbf9691248|0/19/1/0|
|4 BOTH|1 / 3|8777c7d1e1ec9233427f1e5416a21bd3648a97605e06469d4e9da504a6f9b9ae|0/53/24/0|

[Independent run 49020993210](https://github.com/Odourman/let-me-out/actions/runs/49020993210) succeeded at 66b8b8a1b869f6ba3db3880ae3bc3d8d86a3289d. Approved V1 with shared X11 helper SMOKE_PASS, kit Gopher 0.55 separate from stock 0.57.2 measurements. Stella 6.7.1 two reentry sessions ended at 262 lines. See smoke.zip. Custom Gopher observer qualified separately below.

## Menu fault, RAM and control flow

Only five differing bytes in bank 1 F7AE..F7B4 and thirteen in FCE6..FCF4 including unchanged positions within the intervals. MenuDL2 BE..C7 and MenuDR1 EF..F8 reuse C7 (XVSign, QueueLo+5 sentinel) and F7 (BridgeX). A4 is Life+4, idle with four actors. Old READY exit C7=EE F7=50 A4=00 feeds HUD indices 84 and 5, first out of range. Menu-only JMP F7AE to FCE6 zeros A4,F7,C7 after menu use, WSYNC FCEE then A=FF and JMP FF86, F6 return via STA FFF8. HUD F09A on line 218 consumes clean preview before F25B row zero on 220. SP FF at boundary, FD in preparation. Menu scratch is regenerated, gameplay retains its own live values. No additional RAM. See alias logs, static.json, stack.log. Static stack bound 8 bytes to F7 in analyzed paths within 128-byte RIOT including stack. Observed 6 to F9 over replay. Scratch reuse is phase dependent. No universal lifetime proof.

B-only passed 2/15 and 2/32, HUD and DEATH 15/15 and 32/32 with unchanged central composition. Extra alias set B 18/39 versus HUD 39/39 including six waits, 15 prepared Game Overs with scores 1..65535 and BEST 65535, 18 lives cases through 134. Directed seven-index checks cover digit boundaries. Two displayed lives digits wrap visually at 100 (134 shows 34), inherited. Prepared states test boundaries independently of reachability.

## Controller and scoring

Cold recorded controller inputs only, 4204 frames per primary run, first startup 35 lines then 4203 at 262. Nine exits, seven deaths, two restarts, final score 240 with two lives. All 128 RAM bytes compared per frame. B to HUD differences confined to BB/BC in 189 frames and C7/F7 in 186. Three transition frames 98,898,2187 still carry different cached indices until next frame. No protected divergence including projectile XY, enemy movement, collisions, score and recovery. HUD to DEATH RAM identical. Six of 26 B screenshots differ only in lower HUD, zero HUD to DEATH changes. See match logs, extra.log, review.png for READY, A through D, death, Game Over SCORE/BEST 00060 and restart.

Directed score suite 125+140 event checks and 100+90 next-HUD RGB checks. B sequences 24 permutations × four pickup slots, 576 events and 480 pixel checks. Passed including zero floor, debt/net, bonuses, extra-life thresholds, BEST and rollback. Prepared predecessors were injected for directed tests. All-map checks include 104/104 B tile probes, locked/keyed exits A/C top and B/D bottom, 40 matched projectile probes.

## Timing

853 fresh HUD rows identical to prior independent B rows. Drop 240, launch 150, directed 72, XI 39, key-off 160, continuation 96 and simultaneous B stress 96. Minimum overscan margin 181 cycles, tail 22, B stress 537 and 22. Minimum WaitBlank underflow distance 345 is a separate measure. All 108 profiles match including W011 step 2 FPrep to WaitBlank 1335 cycles (inherited +700 vs historical 635). 674 unforced threshold samples 20..33. Forced TIM64T boundary cases including B death skip at 16/17 and take at 18/19.

577 WSYNC observations per B/HUD cold probe max 74 cycles. READY and prepared Game Over each 186 writes. Line 217 wait shifts from 22 to 36 and 25 to 39 respectively, still same line. Lines 222..224 fall from 76 to 75. Eight gameplay HUD waits unchanged, max 75. No measured deadline violation or frame extension. Margin is tight and sampled tests cannot prove universal worst-case timing.

## Rendering and inherited negatives

2194 fresh HUD RGB images identical to independent B counterparts. Older internal reference_exact counters compare another baseline. Broad 768, edge 720, death 288, witness 418. Synthetic missing living masks respectively 133/1728, 1120/1440, 16/288 (also 80 partial), 633/830 with witness runs up to 11 consecutive. These are real limitations in constructed states. Two natural 360-frame runs per version showed 1860/1860 complete living exposures, 465 four-visible frames and no extra white pixels per version. No new spill, animation change or flicker found in samples. No general visibility guarantee. Retain animations. Keyhole clarity remains optional human judgment.

## Audio and rejected alternatives

137 audio cases and 444 matched overlap rows preserve priority. Only 8 of 36 shot starts at tested post-kill delays through 12 had normal attack (12,14,5). Same 28 suppressed on B and HUD. Custom 0.57.2 observer at 2af86eb725739adbf3d9d45cea2ed69eea57da2a flushes audio before render. Each of 0,1,3 matched stock for all 4204 RAM/scan/TIA register observations and 26 RGB samples. Same-execution PCM in pcm.zip. B and HUD identical registers and 2202443 mono s16 samples SHA-256 8501fe0c2fd1cce6453e30ef0c84426b55a55f63003f939e7c3cb230546355a8. See pcm.log.

DEATH changes only bank 1 FB94 and bank 2 F461 from 19 to 8. Channel 0 frequency differs on 28 replay rows, 16 directed overlap differences, same onset and gameplay in scope. PCM hash 982b24083176204ad8510df614b3a8d269dabe7fb61e0d1011891beee7e3df88. Technical scoped pass only. Listening preference remains open.

SHOT and BOTH first diverge at frame 2668 X=81 Y=93 to 92, then 2674 Y=107 to 105. At F338 INTIM drops from 25 to 24, consistent with the 68-cycle extra path crossing a movement threshold. This blocks both regardless of regular scanlines. See timer logs and extra.log.

## Targeted stress controls

Campaigns 48997940208 and 49011949080 were ongoing at review. In D both ROMs sustain hunt 1001 frames at (12,82) and (67,81) with three lives. Control (73,82) gives 63 hunt frames then a lost life. Longer historical runs were not repeated. The position-dependent limitation predates HUD.

Checked 371 entries each in expert37 and speedrunner37 artifacts. Archived terminal search spans 61280 frames in A from 10842 and 67771 in B from 4351. Four enemies dead, key state 2, unlock 0, policy held false, 262 lines. Stock B and HUD replayed original prefixes through 10942 and 4451 and matched sampled states at stagnation onset. See stresscheck.log, tail logs and tails.png. No basis to attribute these loops to invisible live enemies or to HUD. Agent interpretation of key state deserves separate review. No policy changes, complete stress rerun or Pachinko work.

MAIN may continue HUD audition. Physical NTSC hardware, display and controller feel, subjective audio, longer unsampled play and final disposition remain open.
