# Reproduktion av orange färgrevision
Bygg basen i en ren checkout på 9717b5b med den spårade `rom/fullgame/build_classic_expert.sh OUTPUT_DIR /path/to/approved/dasm`. Bygg färgrevisionen 468939a i två separata rena kopior med `bash build-orange.sh SOURCE_TREE OUTPUT_DIR /path/to/approved/dasm`. En ensam byte vid 0x162f (ORA-operanden, oförändrad opkod 09) skiljer dem. Testalternativen fås med det aktiva `ora #$34` ersatt av `ora #$36` (TIA $3E) respektive `ora #$26` (TIA $2E), och korrigerat förväntat hash i den tillfälliga byggskriptkopian. Exakta ROM-hashar i build-test-loggar. Ingen testvariant får publiceras som spelkandidat.

Stella-kärnan `observer-final.so` finns i [Skrauns tidigare evidensarkiv](https://drive.google.com/file/d/1cD-At_ZOSiPp4cVXg4crO759W3COOIwu/view) under `arrow-audit-opt-original/srcarchive/src/deps`, SHA256 `82a500026eb13e0c8e5df989b7aaf4b3d252a9b0ccb1bb4b587aa597488d9f9c`. Python 3, Pillow, numpy, ffmpeg. Arkivet innehåller identiskt titelläge `initial.st` vid bild 8; det är ett oförändrat Stella-sparläge direkt från basen utan POKE. För varje version och läge, t.ex.:
```bash
INITIAL_STATE="$PWD/initial.st" python3 replay.py "$CORE" "$ROM" input-classic.json 4800 matched/classic-base
INITIAL_STATE="$PWD/initial.st" TRACE="75 125 330 470 494 538 807 950 2338 3781 4032 4537" \
  python3 replay.py "$CORE" "$ROM" input-classic.json 4540 matched-trace/classic-base
```
Upprepa med expert samt suffix 34 för kandidaten, 36 och 26 för färgalternativen och m0-off-base/m0-off-34 för pilotkontrollerna. `make-m0-control.py BUILD_DIR PATH` skapar den separata diagnostik-ROM:en som enbart för jämförelsen riktar ENAM0-skrivningarna till oanvänd TIA-adress $3F. Den ändras inte i produktkällan. Därefter:
```bash
python3 compare.py matched comparison-images > comparison.json
python3 trace_compare.py matched-trace > traces.json
python3 video.py matched before-after.mp4
```
PCM kan jämföras via `cmp matched/classic-{base,34}/probe.wav` och samma för Expert. Meny och båda spellägen spelas via faktiska inputsekvenser. Bilder är nativa pixelsamplar; beskärning, nearest-neighbor-skala och annotering ändrar inte färgdata. MP4 är en kodad förhandsvisning, inte pigmentreferens.
