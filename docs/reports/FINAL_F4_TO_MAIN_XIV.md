# FINAL F4 — ROM DEVELOPMENT VII → MAIN XIV
Date: 2026-12-03. Disposition: **DEVELOPER_OBSERVED PLAYABLE TRIAL; not final gate approval.**
Authority: Issue #31 comment 7383520766. No merge, release, PAL conversion or mapper change. D3 and F3 frozen.

## Identity
F3 start 7ef97346f9f60090ab3d922b730d4a04bbc56859; reconstructed SHA-256 00490c7ecde0831f753ccc31342b947780bf715ad6d705eebc33280cab9d288b.
F4 source 3ce9dcc4f5a715f9bed755de6b9c54496fa40035; NTSC F6 16384 bytes; SHA-256 b340f991ebbadf038946ceff2e5413d450edd4748d187961d2a82068c9311a00. Two native DASM builds byte-identical.
Four-actor no-AI control SHA 5d9bb799d38b2c67781fd4d66ee515615bf07e93d0be2230fd54bba3e5f71e07.
Build: from rom/fullgame, python3 build_finish.py --polish --new-gait --aggression 5 --fast-box --animation-polish --curve-audio --music-v4 --fair-key --dual-priority --fast-touch --event-priority --d3-planner --f-edge --f-horizontal --f-ai --f-four --dasm /usr/bin/dasm --out PATH.
Test source 1d96c14ad9822bfe3f956deb88a465d68415e4af; d10379dcd9bfb13f4272c026e5e8494054ab7075 corrects speed-report conversion typo only.

## Implementation
Four active NPC identities throughout spawn, selection, movement, collision, death, survivor scoring and rendering. Fifth legacy RAM slot explicitly inactive, not a fifth actor. Four independent two-bit forms and independent uniform carrier among four: reject LFSR states above FC00, accepted states 1..FC00 inclusive. Preserve original per-identity speed by retaining five-phase movement scheduling with fourth-index phase idle. No speed-up by reducing modulo. Preserve original maps, masks, audio data. Existing D3/F3 P0 assist, vertical reuse and compatible horizontal pairs retained. Priority modulo four. No forced positions or mask changes.

## Native results
- Actual 6502 routines: 65535 distinct LFSR states in both banks; 64512 accepted; 1024 joint form/carrier outcomes, exactly 63 each; 1280 spawn and 1200 cadence cases. 20 native physical exit-score cases; 4 carrier drop/pickup cases. 860 fast-box CPU cases; 96 eight-direction native controller frames all 262; lifecycle test success. 30-frame speed fixtures 6/10/15/20 pixels per actor, corresponding 12/20/30/40 per 60 frames. 
- Native raster: broad 768/768, edge 720/720, pairs 1296/1296 regular 262; zero listed pixel errors in those directed fixtures. Broad full masks 1535/1728; all four simultaneous in 36 frames. Pair 1152 simultaneous two, 144 single incompatible; 2448/2592 full. Edge longest absence 11 frames versus F3 14; broad 3 versus 5. Count-adapted fixtures differ by domain, not exact identical test corpus.
- 384+128 dense fixtures; 1024 timing points; zero expiry; minimum WaitBlank 362/514 and Overscan 714/811 cycles to zero. F3 corresponding 59/134 and 580/710. Not global WCET.
- Nine completed independent 10000-step seed runs, 89793 checked regular frames 262, no bad raster, 45 resets; seed 1223 still in progress at reporting. Seed777 smoke overlaps soak and is not double-counted. Stock Stella ROM-info F6 NTSC recognized, not independent joystick run or physical hardware.
- Directed pursuit: F4 AI vs noAI both 24/24 contacts, mean 62.833 frames; mean vertical conflicts 2.7806765 vs 2.9755478 (6.55% less). F3 24/24 mean 57.333, different count.
- Three adaptive keyblind controller-only runs wait24/127/211: 3891/2479/4261 regular frames, 10/7/10 exits, three deaths each, scores 375/390/300; maximum absence 3/5/3. 542/542 exclusive lit key masks, 538 fully visible (4 physically overlapped), 2377/2377 shot pixels. No listed extra white/yellow/player/shot/PF error in these adaptive runs. No carrier/RNG reads or RAM writes in gameplay driver.
- Same F3 input sequence, 4510 regular frames each: max absence F3 6 -> F4 3. Complete-mask rate F3 10761/13255=81.2%, F4 11006/14705=74.8% (noAI 12021/14764=81.4%). Input replay diverges: F4 no physical exit, F3 11. Thus maximum-gap improvement not general proof of improved visibility. F4 one extra yellow pixel in matched replay, also noAI; not blanket pixel PASS. 982/982 lit key full, 1525/1525 shot pixels, zero extra white/player missing/PF missing. 
- Native same-execution AV via Gopher2600 v0.57.2 source observer per-frame audio flush. 4510 regular captured frames, 2363240 samples at 31469 Hz. No replacement audio. Comparison composite uses F4 track and trims to common AV duration; original unmodified captures archived.
- Optional tail assist (4d5e597a51caf21d5307b085f512547d582f8719) expands P0 reuse after multiple P1 events, FAILED frame334 263 scanlines and raster. Preserved negative. Corrected no-shot gated tail (d00162b31cfc890ce827d5edbdaec2a0f5ebc7ed) two native builds and 10000-step smoke PASS (9977 regular), but not qualified by full raster/AV regressions. Do not select as primary. Further dynamic reuse/flimmer optimization not closed.
- Independent adaptive video workflow 47163047570 started; captures not yet verified at reporting. F3 wait211 and final seed1223 pending. No claim independent verification, exhaustive timing or final closure.

## Evidence / Drive
[ROM](https://drive.google.com/file/d/1V-RZxNMpyaIwSGYzFPWRmkg8bzBt7Rde/view) (Drive metadata size/hash verified)
[Source](https://drive.google.com/file/d/10gjsIFbb5zajbypgaxVd1lZhjgGgNNDB/view) · [Native builds](https://drive.google.com/file/d/1rdh1xQPBEasjs1gDb8HJNFLuHZ2kNCYT/view)
[Comparison MP4](https://drive.google.com/file/d/1yMdVZVZ5pK6to6YnaFK0S4MGrFl08b5c/view) · [F4 video](https://drive.google.com/file/d/1XRHKKWgSmy2pflCV_cyICT2vhul5mVGo/view)
[Native F4 AV/PCM/logs](https://drive.google.com/file/d/16-QGVoOlmqoERF5laKNdEBooQH0ID1cm/view) · [Native F3 AV](https://drive.google.com/file/d/1E-vI1fW5UxReWbG3-jw5fJDbr5bbkd_C/view)
[Raster/timing](https://drive.google.com/file/d/1Q9we_mfMOdw_N0jZejptBQkU3vgR46kQ/view) · [Count/regression](https://drive.google.com/file/d/1XqMUr4hpy7OGkJ8YcdPf8zDczPPzYOAO/view) · [Pursuit](https://drive.google.com/file/d/1lCeEf7TkLqj6ggP1Yc9hpgfX81pmrjvT/view).
[Build/smoke](https://github.com/Odourman/let-me-out/actions/runs/47159917136) · [A/B complete raw test artifacts and logs](https://github.com/Odourman/let-me-out/actions/runs/47160859925) · [Negative tail](https://github.com/Odourman/let-me-out/actions/runs/47161516121) · [Corrected tail smoke](https://github.com/Odourman/let-me-out/actions/runs/47162425092) · [Adaptive AV](https://github.com/Odourman/let-me-out/actions/runs/47163047570).
Recommended primary F4 Combined trial b340f991...; no promotion without review and independent verification. G5_FORMAL_OPEN; INDEPENDENT_VERIFICATION=NOT_RUN.
