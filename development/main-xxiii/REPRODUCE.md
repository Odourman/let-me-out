# Reproduktion • LET ME OUT! MAIN XXIII
## ROM och byggning
Checka ut `9717b5b56782657055b8a144b015dd0e76f00da2` från [GitHub](https://github.com/Odourman/let-me-out/commit/9717b5b56782657055b8a144b015dd0e76f00da2), eller packa upp den separata kompakta byggkällan (224 exakt Git-spårade filer inklusive nödvändiga oförändrade kart-/designfiler). Hela Git-trädet ligger på GitHub. I en ren kopia:
```bash
bash rom/fullgame/build_classic_expert.sh /path/to/clean-output /path/to/approved-kit/bin/dasm
sha256sum /path/to/clean-output/let-me-out.bin
```
Två rena byggen ska ge exakt 16 384 byte och SHA-256 `7d45d940beeb82cf45752e15d208cedf6967d744ecf5bf1666f22710605516ed`. Byggskriptet verifierar självt checksum. För OPT2 tidigare, använd baseline-commit `888ffe1d5e9f2c8b91b254107c11ab7c5c020f0c` och kör det bifogade `build-xxiii.sh PATH_TO_OPT2_TREE OUTPUT_DIR ABSOLUTE_DASM_PATH`; sätt inte kandidatflaggan. Byggt två gånger, matchar den medföljande historiska ROM-kopian samt Drive-originalets registrerade SHA. Originalets oberoende [käll- och resultatarkiv](https://drive.google.com/file/d/1aKv_Bzb6L1jL_CcK-X8woq5-3r6lsxjv/view).
 
Godkänd [toolchain](https://drive.google.com/drive/folders/1Kk5e-WePyS9Abz8On0nRBGpcWVuBvh4F), [X11-hjälp](https://drive.google.com/file/d/1gRmPef2MdPmMY-9YrJYJRSOFPG-vaeNC/view). På hosten med monterad skrivskyddad hemkatalog användes skrivbar XDG_CONFIG_HOME/DATA/CACHE och existerande separat Xorg-adapter (inte patchad toolchain). Actual SMOKE_PASS i `smoke-qualified.log`, tidig hostnegativ separat. Stock Gopher från tidigare [balansarkiv](https://drive.google.com/open?id=1YmtkOIKy2NbXThgtdjyQ7hb04e52Md_Q), SHA `801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da`. Binaries i verktygslådan distribueras inte på nytt.
 
## Spår och skärmdumpar
Native stock: följ `audit/integ-7d45-work/REPRODUCE.md` med originalevidens i `audit/opt-original` och baseline/candidate-listningar från det rena bygget. Scripts i `audit`, `audit/native/analysis` och `audit/xxiii-bounds`. Stock fixtures använder POKEs för de dokumenterade initialtillstånden och läser riktiga RAM-/TIAbussresultat; naturlig rutt är separat. Original fixture/hjälpskript finns även i [utvecklarens historiska OPT2-arkiv](https://drive.google.com/file/d/19B3aas9XZM7y5hflxo-MCqWz2Yll56Yz/view). Det gamla projektobservatörsprogrammets kandidatstopp (flyttade hårdkodade PC-etiketter) står kvar som negativt verktygsvittne; det ersätter inte stock-resultaten.
 
Stella portrendering och gameplay: använd Stella 7-observatören `observer-final.so` SHA `82a500026eb13e0c8e5df989b7aaf4b3d252a9b0ccb1bb4b587aa597488d9f9c` från användarens [Skraun-evidensarkiv](https://drive.google.com/file/d/1cD-At_ZOSiPp4cVXg4crO759W3COOIwu/view) under `arrow-audit-opt-original/srcarchive/src/deps`. Den generiska frontenden finns här. Kör från evidensroten; för `long-native.py` ska checkout eller packade byggkällor ligga i `repo` (rom/fullgame + design). Python 3, Pillow, ffmpeg. ROM är `LET_ME_OUT_XXIII_NTSC_F6.bin`.
```bash
python3 menu-native.py "$CORE" LET_ME_OUT_XXIII_NTSC_F6.bin - 0 repeat/menu-bank0
# Upprepa med startbankerna 1, 2 och 3.
python3 gameover-parity.py "$CORE" candidate-reference.bin - 24 repeat/opt2
python3 gameover-parity.py "$CORE" LET_ME_OUT_XXIII_NTSC_F6.bin - 24 repeat/new
cmp repeat/opt2/gameover.json repeat/new/gameover.json
python3 long-native.py "$CORE" LET_ME_OUT_XXIII_NTSC_F6.bin classic 4800 repeat/classic
python3 long-native.py "$CORE" LET_ME_OUT_XXIII_NTSC_F6.bin expert 4800 repeat/expert
```
Samtliga videor är nativa controller-only-inspelningar. Paketerade `frames.jsonl.gz` innehåller input, raster och RAM för faktisk valt framförande; kallstartsfaser kan variera mellan emulatorstarter. Policy och logg sparas för varje vald inspelning. Tekniska mätningar bygger på den kvalificerade stockdebugger-serien, inte videon. `MANIFEST.sha256` hashar de distribuerade filerna; inne i ZIP finns ett separat manifest för varje ingående fil.
