# VIDEO STRESS TEST XVI → MAIN XVIII — CHECKPOINT 2026-12-12

Disposition: PARTIAL / QUALIFICATION_PASS / CAMPAIGN_IN_PROGRESS. Not independent product verification, release, or completed longplay campaign.

## Authority and identity
Read AGENTS, live work queue, developer receipt #7653940919, MAIN receipt #7654064878, and previous V11 stress workflow. Frozen base b706c9bc28843dd4cf65f2ee73831c07b9f1c3c4. Three Drive originals independently SHA-256 verified, each 16384 bytes:
- B: afbcb864e7a0dcb017cc60d9c3fbb008687666d60134a9d7d0c76e82b3469149
- HUD: e22b375c3a0b8d3776c94f080436dc1a918cefdf077988df405fd47a5fea5390
- DEATH: 204861e660d8c771157135e229ea395ffe89da7c1ef2aa23f397a5cbf9691248
B/HUD differ by 18 bytes bank 1; HUD/DEATH differ by two tone values (19→8). No game source, AI, maps, rules or ROM edited. Compare frozen base to test implementation 0331ffe43368739ed75044d6cf6b1a40f4e0cc82: only three added test/workflow files.

## Previous work
V11 test workflow at a249506739cf21627cd31d74f1e0cde4724daef9, run 46713625514: downloaded both actual archives, CRC OK. Each top/bottom 10×926 frames, 9250 regular per side, 10 startup 40-line frames each; zero exits, top 0 and bottom 4 lives lost. Silent recording, some policies inspect hidden key carrier, unsuitable as natural play for XVI. New adaptive policies use RGB only; diagnostic RAM is read after action, never fed to decision. Fixed replay uses seeded input independent of image. Seed determines policy and menu wait, not direct game RNG injection.

## Local pilot
Official toolchain V1 archive SHA b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b. Verified archive contents; common X11 helper ultimately gave actual SMOKE_PASS, exit 0. First two attempts timed out. Native DASM, stock Gopher 0.55.0 and Stella 6.7.1 smoke pass. Gopher 0.55.0 lacked required capture/controller interface; not used as gameplay proof. Local real Stella joystick sessions reproduced known B startup HUD corruption: 1536 differing upscaled window pixels versus HUD confined to lower region, HUD and DEATH identical. Local display recordings not exact emulated frame counts or matched inputs. SDL disk audio timebase unqualified; raw negative preserved, no replacement or normalization.

## Actual Actions qualification
Run https://github.com/Odourman/let-me-out/actions/runs/48997940208 ; qualify SUCCESS, campaign in progress when checked. Twin native builds match; stock Gopher 0.57.2 versus separately qualified native TIA observer: 3×360 regular frames per backend, same trace per ROM. 12 adaptive HUD policies ×300 regular frames, 12 distinct input hashes, 2987 active frames. Across 18 sessions: 5778 executed frames including 18 startup 35-line frames, 5760 regular 262-line frames, 4811 active. Adaptive room indices 0/1/2/3: 111/2436/411/29 active frames, heavily skewed. Adaptive totals 38 shot starts, 8 deaths, 6 NPC live-to-nonlive transitions, 1 key drop, no exits or positive score. No inference of long-term balance; no claim that NPC absence candidates are genuine sprite defects. Matched B/HUD/DEATH: identical input and logged state digests, one death each at frame 317, five shots each, zero exits; HUD/DEATH identical RGB digest, B differs. Same-execution audio 188640 samples/variant at 31469 Hz, 524 samples/regular frame; decoded B/HUD PCM identical, DEATH differs in 1899 samples from 5.278337 to 5.475166 sec (death onset); zero clipped samples each. Native mux FFV1 160×214 + FLAC, 5.994 s. This proves a bounded audio delta without observed gameplay divergence, not subjective superiority nor general equivalence.

## Campaign and limits
36 personality/ROM combinations, 4 sessions each: 72120-frame adaptive longplay seed 101, 6000 adaptive seed 307, two 6000 matched seeds 401/409. Target 1081440 regular frames/ROM, 3244320 total, excluding startup. External CI active; target NOT counted as executed. No 20-minute completion or million-frame claim. All twelve policy families implemented: beginner, casual, expert, speedrunner, pacifist, destroyer, score-hunter, survivor, camper, panic, explorer, saboteur. Qualification proves controller diversity, not human skill fidelity. Pilot agents did not exit any room; their pathfinding and key acquisition competence must be evaluated before balance conclusions. Coverage, event classification, exact sprite masks, sound cue classification (including suppressed shots), requested highlight videos and human listening assessment remain incomplete. Chosen frame/sample rate, seeds, bounded parallelism and pixel-only policy implementation are technical test decisions, not game design changes.

## Published evidence
- Local pilot 7723825 bytes, SHA 3237eafad37b50f389f4fe4374ce5621bfd91c85be5dea3873a52a75d5802ed3, 93 manifest entries verified: https://drive.google.com/file/d/1hGCF0CEUbVSkPkBLjEy-Os1N47TeM6eS/view
- Rejected SDL raw 78651209 bytes, SHA fb285c10ebdfac7b3adad08aa431454dd52af2ea07f70cfa34bc7d21f6da17fd: https://drive.google.com/file/d/1M8PjcENsQg8Py859xjfUsAxZzl0dju7D/view
- Qualification 6740796 bytes, SHA af086862d0015ae8ca237d4cc57cf4761027efb4042c46da3b666537d39aa73a, CRC OK, all 1399 manifest entries verified: https://drive.google.com/file/d/1oW3yug7CdiRdjOEBgrZxVZqU6hrYdE0r/view
All three uploaded to official project Drive, downloaded again and hash checked. Qualification GitHub artifact 16626808640, runtime artifact 16626134500. Test source: stress-tests/xvi/campaign.py, aggregate.py; workflow .github/workflows/xvi-multi-personality.yml.

## Recommendation
Retain HUD as primary provisional candidate; retain DEATH as separate audition and B as frozen rollback. Prior developer shot suppression result and rejected SHOT/BOTH variants not newly verified here; do not reinstate. Known B HUD defect reproduced; no new confirmed game regression in this bounded qualification. Investigate sprite absence candidates with frame/object masks, and zero exits/room imbalance with agent competence controls. Do not approve final balance, hardware, visual quality, or release from this sample. G5_FORMAL_OPEN unchanged. No promotion or merge. Full campaign final evidence has not yet been received or reviewed.
