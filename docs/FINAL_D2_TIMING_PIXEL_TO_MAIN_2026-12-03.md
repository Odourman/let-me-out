# ROM DEVELOPMENT VI → MAIN XIII — FINAL D2

Authority: Issue #31 comment 7370954005. Status: DEVELOPER_OBSERVED, READY_FOR_RENEWED_HEALTH; not independently verified or approved for release.

## Frozen identities
- D1 baseline b7bca289f3d2d53760a02693fd1d479eb24c4d0d; SHA256 7c247e277a02b8c14679bda7440b02e7aa76eb67848cfb02499ab9d48a98c054.
- Timing-only 63fedeb666222632533e4352faa5d0e1ba957025; SHA256 e3f75606d771b3c635d1c52f5ea761abb83688b4c112613d481506e80c8b8506.
- Pixel-only HEALTH E4 581c5679e8dc46957fdfa1bb7ad77b0ee5d4c95d; SHA256 722fa8717bcbaeafd40ad6ad3a99515bd685c538531ed233146c4f2e9cacba7d.
- Combined D2 source c0dd2241a5589a8d79cd016963fa309b7666c96f; binary archive 66478fc4c4d1fcdc10a1df4e83d409996e11b541, rom/fullgame/results/final-d2-timing-pixel/let-me-out.bin; SHA256 55ca3e615b7f21237c038da0dda990fe4b371c091e516d05bea957adb57c67e7; Git blob a49e7c6969d721f93827a24eca2abd49ac3a9a14 (read back from immutable archive). 16384 bytes F6 NTSC. Per-bank differences vs D1 [24,0,619,24] including relocated code/tables; music/HUD bank1 identical. No new persistent RAM, changed timers or visible-line schedule.
- Build from rom/fullgame: python3 build_finish.py --polish --new-gait --aggression 5 --fast-box --animation-polish --curve-audio --music-v4 --fair-key --dual-priority --fast-touch --event-priority --dasm /path/to/dasm --out <dir>.

## Root cause and repair
Pinned stock Gopher2600 v0.57.2 SHA256 801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da. Controller-only D1 seed777 step9336 reproduced 263 scanlines after 9312 checked 262-line frames. Actual opcode/bank-validated trace (not exhaustive every instruction): both WaitBlank SL24 CL79 INTIM13 remn2e; HUD SL224 CL148. First TryMove SL239 CL28/31 (D1/D2). First full box legal; NPC conflict forces alternate TryMove. TryAnother SL246 CL-2 / SL245 CL31; Touch SL254 CL-20 / SL252 CL40; SkipUpdate SL257 CL91 INTIM00 / SL255 CL151 INTIM02; Overscan SL258 CL-65 INTIM00 remn19 / SL256 CL-5 INTIM02 remn1d. Difference 132 CPU cycles. Frame pre-WSYNC SL258 CL-32 / SL257 CL70; actual 263 -> 262. Timer did not underflow; overscan work arrived too late. Inline original modular AABB predicate in NpcOverlapLoop instead of JSR Overlap plus BCS; no changed geometry or retry policy. Timing-only completed 10000 steps, 9977 checked 262. Old seed911 step3882 D2 overscan INTIM03 remn23 vs archived D1 INTIM01 remn1f, 262. This is measured path improvement, not globally proven WCET or permission to spend overscan gain in VBLANK.
E4 exact patch: move existing lda (P0Ptr),y / sta GRP0 to immediately after WSYNC in BottomBorder. Four maps, both door states and gait phases, legal y153-159: 448 per ROM, extra yellow 24 -> 0; missing player 0. Room B (35,159), extra (40,181) corrected.

## Regression
- https://github.com/Odourman/let-me-out/actions/runs/47059961809 : 22/22 jobs; 15 x 10000 controller stress, six adaptive keyblind natural games, native build.
- https://github.com/Odourman/let-me-out/actions/runs/47060997290 : 5/5 extended 20000 steps each (777,2026,481,1703,9237). Combined 250000 steps, 249540 checked regular frames all 262, no bad. Includes formerly cancelled 2026 completed. Extended raw intended metadata mistakenly 10000, actual completed 20000 and 19977 checked each; fixed test-only metadata f87818c766c84691c26a2ad667906dbaea5973fa; preserve logs. Natural six 25688 frames, 25682 regular262, 33 exits; best 8, not ninth blind exit.
- https://github.com/Odourman/let-me-out/actions/runs/47060379508 : directed CI success: 28800 cardinal cases incl all16 indices; 65536 inline AABB CPU cases exact (max35 cycles); RNG full65535/61440 accepted/5120 joint each12; score33, progression96, extra-life66+66 recross; 34 native event cases; 860 walls; door/BEST/lifecycle/banks. Local 40/40 K1/E1, 180 speed frames, 96 direction frames,32 partial blocked diagonals,120 key fixtures, native audio lifecycle 64 regular frames. Corrected initial local player harness env flag; negative retained. Actual natural stack observer both parities 3691 frames minSP F8, 7 bytes max; no observed F6 overwrite.
- https://github.com/Odourman/let-me-out/actions/runs/47060632112 : Stella 6.7.1 smoke success, 7 screenshots (first black, six gameplay); not full equivalence verification.
- https://github.com/Odourman/let-me-out/actions/runs/47061563991 : all four identities built twice exact and archived. Failed manual blob-transfer reconstruction rejected by identity guard, never published; CI-built archive is authoritative.
- Strict same-Y 840 regular262; D1 counts reproduced exactly full344/2040 and max absence [14,14,14,8,4], no extra/missing player/shot/mask/PF/key. Broad2160 regular262 full4408/5520; zero extra white/yellow or missing player/shot, zero extra gold. Artificial wall missing260/key-lit missing1200 equal exactly twice archived 1080-frame E4 fixture counts; invalid fixture placements, not natural failures. No claim universal four-frame max or flicker improvement.
- Natural replay3691 exact D1 public states/raster hashes; 3529 stable active frames; 692/692 shot; 183 key-visible frames177 full+6 genuine overlap. Actual native same-execution video 3690 regular frames 61.443325s and TIA WAV1933560 samples @31469Hz, no synthetic audio or gain. 3691 audio register rows equal; bass raw samples exact, channel0 differs150384 of1933641 including boot due subframe timing. No design changes, no subjective listening claim.

## Permanent delivery
Drive project folder https://drive.google.com/drive/folders/1HJwAJlT0TZpvR93g8MtmpCtg0iZVjw7u
ROM https://drive.google.com/file/d/1dwbLTJOUvtXRk9LV0Osb7PAQQy9aCZJy/view
Video https://drive.google.com/file/d/1hwzXHIKHWl9M37Qw06ilmbK6lChxN15m/view SHA256 5702b600d1908b97666e1f127528d2298d10edf42e3f2f54615c45c6b273ab42
WAV https://drive.google.com/file/d/1PoCH5ner_LU0t-r3172SiQqI_nCLnIF-/view SHA256 951f842f954488289f6ad8797f5493b639f3874387217ca61abc54017a5ba82e
Comparison https://drive.google.com/file/d/1lJYRmJ7IUxmPOtj_C0yMyEumKPVgFZqy/view
JSON full test report https://drive.google.com/file/d/1HAv6WJTL4lGM8GPo7OrpqOSqUtxDN_zo/view
Source/ROM https://drive.google.com/file/d/11QhRZX0AWMuHdrzJZatQX65lKKwEGNVm/view SHA256 3402a7271ecf76fa96169c23a79d43b7fd2653b691b1a8c4ab8cbf3fd6762ee6
CI1 https://drive.google.com/file/d/1ffMX1Ok5E04PJUDK494zchEpUYr2z9MM/view SHA256 d52d553b02636dba72fae2278e77fd254d4147c9b35c851184295dab42081b57
CI2 https://drive.google.com/file/d/1lgl290tqQ_bVkMHMgmjPwtA5hEbaStjB/view SHA256 993a3ce080b76557b68273b465174953628e159f1b5dc74aae363ba749e223c9
Native AV https://drive.google.com/file/d/1gQsb7rcK8PGJapYXjAJWFVH4RBR1h7Lr/view SHA256 ee2939242746d164ba715ce0fd043a59e8e847eedd244cb8a0ba3e7c6aaab337
Native tests https://drive.google.com/file/d/1qe9JHwWnlLNxA_JxRD1DTydLyx9x0EYX/view SHA256 7a62ab632a92b8e7b4da39150fdc5ad0a88e0b8156161551f1a472a43fa0d6a1
All 30 CI artifacts downloaded, CRC and embedded identities checked. All package CRC good. Uploaded ten files to official Drive, folder listing confirmed.
## Handoff
Recommend MAIN commission renewed independent HEALTH on exact D2. Full instruction-level worst-case/high-tier bound, universal RIOT/stack/WCET, physical hardware and independent verification remain open. No new flicker/AI work, no promotion, merge, release or PAL. D1 known failure and all negative witnesses preserved. G5_FORMAL_OPEN; INDEPENDENT_VERIFICATION=NOT_RUN.