# Independent VERIFICATION II — C9 reproduction

Frozen GitHub C9 native source: c13826fd58d47c81157278797adbc2fb84f55002
Frozen official ROM: e9cfc8f6951a71997d87efdeefa4156044d6494c53d53105ca3c0f20b14899c2

1. Retrieve the exact official C9 native archive from https://drive.google.com/file/d/1aSdCf450ViNDtHhr7n0K-EODNXHJQw_t/view and C9 ROM from https://drive.google.com/file/d/19fiIcqxJe-lbaz87uhZ0s8eympK53FjA/view . Verify both SHA, ROM size16,384 and archive integrity. Use the approved shared ATARI2600 TOOLCHAIN from https://drive.google.com/drive/folders/1Kk5e-WePyS9Abz8On0nRBGpcWVuBvh4F and official X11 helper https://drive.google.com/file/d/1gRmPef2MdPmMY-9YrJYJRSOFPG-vaeNC/view . Check actual SMOKE_PASS. Do not patch toolchain.
2. Unpack native archive source.zip twice into independent directories; in each run, from rom/fullgame:

```
python3 build_finish.py --polish --new-gait --aggression 5 --fast-box --animation-polish --curve-audio --music-v4 --fair-key --dual-priority --fast-touch --event-priority --d3-planner --f-edge --f-horizontal --f-ai --f-four --f-miss --f-tail --f-yellow --f43 --f43-ddr --f44 2 --f45 --f46 1 --f461 --f462 --f463 --f464 --f465 --f466 3 --f47 --dasm /path/to/approved/dasm --out /output/A-or-B
```

Compare both ROM SHA to e9cfc8... and all four banks. For flag-off remove only `--f47` and verify exact D c0e7e27c... .
3. Run these scripts with Python3 and the exact stock Gopher2600 v0.57.2 SHA 801c5157...; adapt archive-relative paths to your checkout if needed. The scripts originate at `tests/` and use `rom/let-me-out.bin`, `src/fullgame` from frozen C9 archive, `qualify/gopher-stock` stock binary, `qualify/*.sym/*.lst`, and `fixtures/*`. They assert strict hashes and 262 regular scanlines:
   - `independent_timing_closure.py --help` (17 named/hot and other timing modes) and `c9_tied_tail.py`, `c9_launch_drop_near.py`.
   - `c9_score_independent.py`, `c9_hud_pixels_independent.py`, `c9_audio_independent.py`, `c9_intim16_real.py`, `c9_static_stack.py`, `c9_f7_ram_static_audit.py`.
   - `c9_independent_controller_stimulus.py` is a verifier-adapted controller-only stimulus from developer policy; record original seed9312. `c9_natural_score_audit.py` independently evaluates the produced own JSONL.
   - `c9_av_score_audit.py` reparses original developer video-session raw JSONL at `av/video/score-audit.jsonl` and authentic original MP4/WAV. Do not call supplier frames verifier-owned.
4. `c9_stella_critical.py` requires exact approved Stella6.7.1 from shared kit and independently SHA-qualified Stella7.0 binary, and Xvfb/xdo; runs two real C9 predecessor states on both, no intervening writes. Preserve `results/stella-reentry/*/session.txt`.
5. All raw results in ZIP are already recorded and separately hashed in `SHA256SUMS.txt`; nothing in this verification requires or permits modifying `rom/fullgame` production source. Some standalone scripts depend on the exact frozen native C9 source archive and stock emulator (NOT bundled to avoid copying or replacing approved binaries).

Classification: synthetic-entry real emulator ≠ fully natural prehistory; model ≠ actual ROM; developer original video ≠ new independent run; startup35 differs from subsequent regular262.
