# F4.2 INPUT RECOVERY — ROM DEVELOPMENT VII → MAIN XIV
2026-12-03. Order: https://github.com/Odourman/let-me-out/issues/31#issuecomment-7393741166

## Disposition
USER_REPORTED_INPUT_FAIL / ROOT_CAUSE_USER_UNDETERMINED / ROM_INPUT_PASS_TESTED_ENVIRONMENTS / PRODUCT_APPROVAL_BLOCKED.
No new gameplay ROM or renderer changes authorized by evidence. Keep F4.1 Miss-Tail-Yellow frozen at 7303876a5245699e9bc365991264676010d5adfb, SHA-256 6c134aa3dbb237f46a034b85aaa43c60b48fe0d9ed5d09194cf24add7c3f38be, 16384 bytes NTSC F6. Original and both previously built native DASM binaries match. Existing builds reused and rehashed, not freshly rebuilt game code. Graphics, four enemies, mechanics and audio unchanged byte-for-byte.

## Actual emulator evidence
Diagnostic-only branch rom-dev/f42-input-recovery; test commit a5e79a1bc2ac13aaefcab668848d451777a49cda; portcheck source commit 75c65699410a9cdbcedcce6b3b508337524c4149.
https://github.com/Odourman/let-me-out/actions/runs/47220257783 — 10/10 SUCCESS.
Gopher jobs 144660319178 (F4), 144660319604 (Tail-Yellow), 144660319857 (F4.1). Each: 128/128 directed motion frames, 32/32 neutral, 4/4 Fire/projectile, 4/4 held-no-repeat, 4/4 release/repress, 4/4 Reset, 4/4 Select no-op, natural Game Over then restart. Four maps, cold starts, no injected game RAM. Real controller playback, Game Over frame 4249 on selected ROM, Fire restores 3 lives and score 0. Eight directions individually tested; Fire+right tested, not exhaustive Fire-direction combinations. Regular checked frames 262 lines.
Stella 6.7.1 and 7.0 selected auto and forced joystick passed actual sprite bounding-box motion, neutral, Fire+right visible projectile, release motion, title start, reset. F4 and Tail-Yellow auto passed 6.7.1. Jobs 144660319827, 144660319886, 144660319982, 144660319751, 144660319981, 144660319950. Wrong-port negative 144660319748: -sp YES, ordinary P1 Space+Right leaves title unchanged; P2 Fire mapping starts game. This reproduces a menu symptom, not proven user's failure. No physical hardware test.
Comparison hashes F4 b340f991ebbadf038946ceff2e5413d450edd4748d187961d2a82068c9311a00; Tail-Yellow 7473f62f97a9f0543a1c82ff0bd17e4c4dc2e09532bb196eeb7d0f36c5af1d0f.
## Source/listing audit
Bank 2 Gameplay F153: AD 80 02 49 FF 4A 4A 4A 4A AA reads active-low high SWCHA nibble. KeepAim F16E A5 0C 30 2E reads INPT4; FinalMenuInput FBC6 A5 0C 30 07. SWCHB F0CD AD 82 02; ResetGame F0D3. Select intentional no-op. VBLANK values 0/2 on inspected paths, no intentional bit-6 latch. All banks vector FF80, switches bank0, boot SEI CLD LDX FF TXS and clears RAM/TIA. Game does not explicitly initialize SWACNT/SWBCNT; both observed zero in clean emulator boots. Do not speculatively patch this; nonstandard reset remains untested. Inactive fifth LastDrawn alias not input. No detected non-joystick left-port signature in inspected Stella 6.7.1/7.0 controller detector; auto detection actually identifies joystick/NTSC. Runtime read-only PEEK, not exhaustive instruction trace: [SWCHA,SWACNT,SWCHB,SWBCNT,INPT4,INPT5] neutral [255,0,63,0,128,128]; right-port right+fire [247,0,63,0,128,0]; left fire [255,0,63,0,0,128]; directions R/L/D/U 127/191/223/239; RU/LD/RD/LU 111/159/95/175. Both DDRs zero in observations.
## Diagnostic ROM
Separate 4K native DASM ROM LMO-PORTCHECK-NTSC.bin SHA-256 66a32adac29fccd216c10e733bb3a15788ebc087a7290ab4c45bcd560def3f8a. Two native builds identical. https://github.com/Odourman/let-me-out/actions/runs/47220811446 — job 144662235933 SUCCESS, 10 individual signals, 10 release, 2 combined (one per port), actual pixel evidence. Independent test program, not externally established commercial reference game. Top five bars grey = P1 U/D/L/R/Fire; lower five blue = P2. Green indicates signal. A commercial known-working joystick game on same hardware is still useful as comparison.
## User retest
Use left port/player 1, cold boot (no saved state), press then release Fire. Holding Fire freezes movement by original rules. Stella per-game Left/Right Controller Joystick, Swap Ports NO, NTSC F6. Tested explicit command: stella -lc JOYSTICK -rc JOYSTICK -sp NO -format NTSC -type F6 "LET-ME-OUT-F41-MISS-TAIL-YELLOW.bin". Exact MD5 ebe8562742d01002ee887aabc0a086fe .pro provided, sidecar auto-loading not separately tested. If only lower bars react, correct mapping/port. If no bars react, troubleshoot input path. If all upper bars react and game fails, investigate platform-specific incompatibility. Need device model/emulator version, controller type and port, whether title or active room, and portcheck results. User-specific root cause not established; no hardware claim.
## Published evidence
Official Drive parent 1HJwAJlT0TZpvR93g8MtmpCtg0iZVjw7u.
- Kit https://drive.google.com/file/d/1lOovHsPb0d1guxy1g6Ny3pnpbtJCiuiq/view (metadata SHA verified 636c1e739007a977cb61eac90fede204a2305cbd9dbf110f4545b1d213dd7bfc).
- Native diagnostic https://drive.google.com/file/d/1ZmgNCcjwU7w_zdXKK4ZoiOA6rYJHQQNG/view
- Gopher selected https://drive.google.com/file/d/17dBU1IWozVvFdHNS571poMg9KlGrL00S/view
- Stella 6.7.1 https://drive.google.com/file/d/155OqFKcGp6R5TmR1RURVbxFP_6IvehRv/view
- Stella 7.0 https://drive.google.com/file/d/1iPsDfATLxu9rJBkyJc0XTmExb2IPpQi6/view
- Negative https://drive.google.com/file/d/1GT5TpdWHxY2DKCkS19LAYJ4sWsq4y3Yn/view
- Previous exact-ROM gameplay AV https://drive.google.com/file/d/1IIVlNZY9_fYO6WUhufyrxd522OhDSGYi/view (not new video).
No promotion, merge, release, mapper/PAL change, HEALTH or independent Verification. G5_FORMAL_OPEN; INDEPENDENT_VERIFICATION=NOT_RUN. Await targeted user reproduction, not a claim of repaired physical controls.
