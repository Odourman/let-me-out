# GRAPHICS II — XVI-HUD Safe Final Visual Polish Lab (2026-12-13)

**STATUS:** SOURCE_ONLY / NOT APPROVED / NO PRODUCT ROM EDIT / NO NEW EMULATOR RUN.

- [Full Swedish advisory and byte-accurate report](REPORT.md)
- [Exact glyph bytes, indexes, bit masks, ROM deltas, validation](SOURCE_ONLY_VALIDATION.json)
- [All candidate exact byte changes (CSV)](EXACT_BYTE_DELTAS.csv)
- [Reproducible read-only source/PF rendering script](render_lab.py)
- [Pixel font atlas: original and three proposals](pixel/FONT_ALL_10_SIDE_BY_SIDE.png)
- [HUD source-like layout comparisons](pixel/HUD_NATIVE_STRIPS_COMPARE.png)
- [Game Over and READY source-only previews](pixel/MENU_READY_GAMEOVER_SOURCE_MOCKUPS.png)
- [Archived emulator video frames beside source-only baseline/candidate](REFERENCE_VS_SOURCE_MENU.png)
- [Native HUD gameplay video still and synthetic font study](GAMEPLAY_REFERENCE_AND_HUD_FONT_STUDY.png)

Reference images extracted from archived XVI gameplay videos. The videos are H.264 and these are **VIDEO-DERIVED EMULATOR REFERENCE**, not fresh native TIA screenshots. All pixel/font alternatives are **OFFLINE_PIXEL_MOCKUP**. Graphic data and original-product hashes are frozen. No new builds or emulator runs; no toolchain smoke required/claimed in this lab.

Reproduce source-mockup output:
```bash
python render_lab.py --rom /path/to/LET-ME-OUT-XVI-HUD-NTSC.bin --out /output/directory
```
This checks the exact pinned ROM SHA and generates `SOURCE_ONLY_VALIDATION.json`, `EXACT_BYTE_DELTAS.csv` and sample PNGs, without any `*.bin` outputs or editing the ROM.

MAIN recommendation: **RETAIN_XVI_HUD**, optionally let user compare the 4-byte `HUD_S1_CLEAN_ONE` source-only font before any separate implementation scope.
