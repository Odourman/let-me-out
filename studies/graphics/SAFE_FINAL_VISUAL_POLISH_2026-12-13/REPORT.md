# LET ME OUT! — GRAPHICS II / SAFE FINAL VISUAL POLISH LAB
**Datum:** 2026-12-13. **Mottagare:** MAIN XVIII. **Status:** `SOURCE_ONLY_ADVISORY / PIXEL_TABLES_CHECKED / NO PRODUCT EDIT / NO NEW EMULATOR RUN / STOP_TO_MAIN`.

## 1. Slutsats
**Rekommendation: `RETAIN_XVI_HUD` tills det finns ett tydligt positivt mänskligt bildval och separat teknisk kvalificering.** Den frysta XVI-HUD-versionen är oberoende `VERIFICATION_PASS_WITH_LIMITATIONS`, inte fysisk hårdvaru- eller produktgodkänd. Den mest lovande mycket begränsade estetiska förbättringen är **HUD_S1_CLEAN_ONE**, som ändrar fyra **databyte** för siffran 1 i samtliga fyra bitplansorienteringar, utan ny skanningsrad, tabellförskjutning eller instruktion. Skillnaden är liten, särskilt jämfört med risken att ändra en gemensam font som används i HUD och meny. Det här är **inte en verifierad ROM-ändring**.

**Viktiga begränsningar:** Existerande gameplay-HUD har observerad max 75 cykler/scanline, särskilda kontroller 76 cykler historiskt, och överskans-/tail-marginal omkring 22 i vissa profiler. Endast oförändrad instruktionsekvens och adresser ger en stark statisk timingförväntan, inte ett fysiskt PASS. Inget produkt-ASM eller BIN, inga fiender, sprites, animationer, väggar, AI, fysik, ljud eller spelregler har ändrats av GRAPHICS II. B-only rollback och DEATH ljudpitch-val förblir separata.

## 2. Exakta källor och identitet
- Arbetsorder: [Issue #31, MAIN XVIII #7666495231](https://github.com/Odourman/let-me-out/issues/31#issuecomment-7666495231).
- Pinned produktkällcommit: `b706c9bc28843dd4cf65f2ee73831c07b9f1c3c4` (`rom/fullgame`).
- XVI-HUD faktiska Drive-original: [16 384 byte F6 NTSC ROM](https://drive.google.com/file/d/1NhmzkWntsvmh1tntaAwXa6QskZU0RlFo/view); **SHA-256 omräknad från nerladdat BIN** `e22b375c3a0b8d3776c94f080436dc1a918cefdf077988df405fd47a5fea5390`. Konfiguration `LMO_B_GEOMETRY=1 LMO_AVHUD=1 LMO_AVSOUND=0 --bz 4 --xv 5`.
- [VERIFICATION II:s frysta XVI-rapport](https://github.com/Odourman/let-me-out/blob/7cdd3cdf263803ac536ab7edf4bde7071f1a1226/verification/xvi/REPORT.md): oberoende `PASS_WITH_LIMITATIONS`, 15/15 och 32/32 menykontroller; 39/39 utökade; 2194 återgivningsfall; 853 timingrader; max 75 hud; 22-cykel-minimummarginal i tail. Inherited tekniska brister och hårdvarubeslut kvarstår.
- [XVI-final videoförteckning](https://github.com/Odourman/let-me-out/blob/f633bf8213712ced345c08ae1ee6d68e94db9fe1/stress-tests/xvi/VIDEO_INDEX_FINAL.md).
- Två arkiverade emulatorplayback-videor från Drive: [READY/HUD/Game Over](https://drive.google.com/file/d/1A5uhAOvIxHrtGwXw4hWSXZeGD81qz1Ri/view) SHA-256 `6bf73531ca1a40b6da71f492ce540e050ec1435c43d881cfbc9847d182fcf6c4`, [Game Over/restart](https://drive.google.com/file/d/1ULsJUas1Yyzx2N465EFGeU9KI3o7nkd7/view) SHA-256 `b9dbb8f6f0f6862a868221c7055dea129c08fb3bdaedd822e335672e7dbc6ae0`. Bildrutor avkodade med `ffmpeg 7.1.5`; **VIDEO-DERIVED EMULATOR REFERENCE**, komprimerad H264/AAC, **inte** nya bitexakta TIA-captures. Inget nytt emulatorprogram har körts; därmed inget nytt `SMOKE_PASS`, och toolchain behövde inte återställas.
- `AGENTS.md`, `docs/CURRENT_AUTHORITY_STATUS_AND_WORK_QUEUE.md`, aktuella MAIN XVIII-beslut, original-Drive samt explicita senare beslut granskade. Äldre V9 är endast navigation, inte statusauktoritet.

### Granskade källfiler (pinned)
`rom/fullgame/arcade_hud_font1.inc`, `arcade_hud_font2.inc`, `arcade_hud_font3.inc`, `arcade_hud_rows012.inc`, `arcade_hud_rows34.inc`, `arcade_hud_lives.inc`, `arcade_hud_setup.inc`, `polish_menu.inc`, `polish_menu_data.inc`.

## 3. Raster och faktiska tabeller
Alla ändringsförslag ligger i **bank 1** i en F6-ROM. ROM-filoffset beräknas som `0x1000 + (CPU-adress - 0xF000)` för den aktuella banken, **inte** ett påstående om hela runtime bankswitch-sekvensen.

| ROM-datatabell | CPU-adress, 50 byte | Innehåll |
|---|---|---|
| `HudNormHi0..4` | `$F924..$F955` | 3x5 glyph, `aaa00000`, vänster PF1 |
| `HudNormLo0..4` | `$F956..$F987` | samma glyph, `0000aaa0`, vänster PF1 |
| `HudRevLo0..4` | `$F9AC..$F9DD` | omvända bitar, `00000rev(aaa)`, PF2 |
| `HudRevHi0..4` | `$FE99..$FECA` | omvända bitar, `0rev(aaa)0000`, PF0/PF2 |
| `HudSmallBCD` + `HudSixteenBCD` | `$F9DE..$F9FD` | **helt orörda** |
| `MenuL0/L1/L2`, `MenuR0/R1/R2` | `$FC00..$FC95`, 6×25 byte | **helt orörda** statiska READY/Game Over-textblock |

PF0 visas bit 4→7, PF1 bit 7→0, PF2 bit 0→7. Varje PF-bit täcker fyra TIA-färgklockor. `HudRow0..4` skriver fem digitalrader med `WSYNC` och oförändrade registeradresser. De fyra fontsituationerna (NormalHi/Lo och ReverseHi/Lo) är avsiktligt parallella; en ensam ändrad kopia skulle ge olika former beroende på sifferposition och vara ett direkt underkännande.

`polish_menu.inc` återanvänder `MenuL*/R*`-rader: READY och Game Over delar den statiska radgruppen **15..19**. READY använder grupperna **20..24 och 15..19** (5×8 rader, två block); Game Over använder **0..4 / 5..9 / SCORE-siffror / 10..14 / BEST-siffror / 15..19** med fasta höjder (4/3/8/3/8/4 plus övergångsrader). Dynamiska menydigits använder samma glyph-tabeller som HUD via `MenuDigitRow`; `AVMenuExit` `$FCE6` och dess A4/F7/C7-nollställning är skyddade. Faktiska nyskapade screen-mockups avkodar sex 25-byte-tabeller från den **frysta ROM:en**, inte en fri handritning av bokstäver. Den visuella vertikala placeringen i OFFLINE-mockup är presentationsstöd, inte körd emulatorbevisning.

## 4. Pixelalternativ och exakta byteförslag
Se `SOURCE_ONLY_VALIDATION.json` för samtliga tio baseline-glyfers fem 3-bitarsrader och exakta byte-deltan; `EXACT_BYTE_DELTAS.csv` för **alla** fyra tabellplatser och både decimala/hexadeciamala bitmasker. Ändringsförslag är inte applicerade i original-ROM och inga experimentella produkt-ROM-filer skapas.

| Variant | Maskändring, källa → förslag | Databyte ändras | Bedömning |
|---|---|---:|---|
| `XVI_BASELINE` | oförändrad | 0 | fryst referens, rekommenderas tills separat beslut |
| `HUD_S1_CLEAN_ONE` | siffran **1**, rad y1: `110 → 010` | **4** | En mer lodrät smal 1 utan extra vänsterstapel, med intakt bred botten; lägst komplexitet |
| `HUD_S2_CLEAN_SEVEN` | siffran **7**, rad y2: `010 → 001`, rad y4: `010 → 100` | **8** | Tydligare diagonal från övre höger mot nedre vänster i 3×5; kan bli visuellt otydligare på CRT |
| `HUD_S3_BALANCED` | S1 + S2 | **12** | Mest synlig i syntetiskt `01717`; större estetisk risk, inte rekommenderad automatiskt |

Exakt byteschema för den enklaste kandidaten S1:

| Bank 1 CPU-adress | Tabell | Före | Efter |
|---|---|---|---|
| `$F92F` | `HudNormHi1[1]` | `$C0` | `$40` |
| `$F961` | `HudNormLo1[1]` | `$0C` | `$04` |
| `$F9B7` | `HudRevLo1[1]` | `$03` | `$02` |
| `$FEA4` | `HudRevHi1[1]` | `$30` | `$20` |

Masken **1** är ursprungligen `010 / 110 / 010 / 010 / 111` och blir `010 / 010 / 010 / 010 / 111`. Masken **7** är ursprungligen `111 / 001 / 010 / 010 / 010` och blir i S2 `111 / 001 / 001 / 010 / 100`. Övriga åtta siffror lämnas pixelidentiska. Undvik kosmetisk `0` med mittstreck eftersom den då kan börja likna `8`.

### Relevanta kontrollsiffror och begränsningar
- Provade visuellt som **OFFLINE_PIXEL_MOCKUP**: `00000`, `00480`, `00500`, `65535`, `01717`, `11111`. Samma femsiffriga format, ingen ändring av poänglogik. Exemplen utan 1/7 är identiska i alla kandidater. Den reella nyttan är därför begränsad.
- LIVES-mockups: `01`, `03`, `09`, `10`, `99`. `134` visas fortfarande som `34` enligt ärvd tvåsiffrig visningswrap. Detta får **inte** korrigeras här eftersom det är en avsiktligt bevarad äldre visningsgräns, inte ett föreslaget gameplaybyte.
- `HUD_S1_CLEAN_ONE` hjälper potentiellt `01` och `10`, men inte `03` eller `09`. `HUD_S2_CLEAN_SEVEN` saknar effekt i ovan nämnda liv-exempel.
- `MenuStatic` och READY/GO utformning ändras aldrig. Menyglyphens dynamiska SCORE och BEST följer samma nya 1 och 7 om en fontkandidat senare skulle väljas.

## 5. READY/GO och Game Over SCORE/BEST
**READY/GO / presentation:** den riktiga skärmen i den frysta kandidaten visar en stor `LET ME OUT`-titel och `FIRE START`. Arkiverad video och källa bekräftar att det inte är ett separat fritt placerat 8×8-textsprite-lager. De nuvarande två femradsblocken med 8 scanlines per rad använder fast bredd och fast antal övergångsrader, med delad block 15..19. En ny titel, centreringslayout eller fler rader skulle kräva ändrade tabellformer och riskera att klippa bokstäver eller ändra Game Over samtidigt. **Ingen tillräckligt säker eller kvalitativt påtaglig separat READY/GO-kandidat** identifierad; behåll oförändrat.

**Game Over / SCORE / BEST:** existerande statiska bokstäver och separata femsiffriga dynamiska värden är läsbara i arkiverad 640×480 emulatorplayback. Endast font S1/S2/S3 ger möjligen en ändring på `1` och `7`; 00060 i den arkiverade videon är identisk. Ingen säker separat text-/placering-/layoutändring utan att röra delade `MenuL*`/`MenuR*` tabeller eller skanning. **RETAIN** de statiska Game Over/SCORE/BEST-bladen och höjderna.

## 6. Nyckelhål
**SKIP / RETAIN** enligt senaste användarbeslut om frivillig nyckelhålsförbättring. Den godkända bruna PF-dörren med svart negativ kontur och nyckelhål måste respektera faktisk raster-/kollisionsöppning, fungerande brunväggspixlar och nyckelupplåsning. Utan en fysisk oskadlig byte-för-byte-kvalificering går det inte att lova oförändrad dörrgeometri/timing/synlighet. Ingen förändrad mask eller keyhole-overlay föreslås. Ingen ny separat svart TIA-figur, förstorad dörr eller förlorad fungerande funktion accepteras.

## 7. Genomförda source-only kontroller
- Pinned XVI ROM SHA256 och storlek kontrollerade direkt från Drive-original.
- Exakt 200 glyphtabellbyte extraherade från korrekt F6 bank 1; CRC och SHA-manifest i leverans. BCD + statiska FC00 6×25 byte bevaras i alla potentiella datavarianter (ingen produkt-ROM genererades).
- **800/800 logiska 3-bitars glyph-/tabellorienteringar** kontrollerade, 0 mismatch: 4 varianter × 10 siffror × 5 y-rader × 4 placeringar.
- **480/480 positionstester**: 4 varianter × 10 siffror × (7 HUD-positioner + 5 menydigitpositioner); alla exakt mappade till korrekta fyra-färgklockors PF-celler i offline-modellen.
- Exakta fyra alternativs ROM-offset och 0/4/8/12 data-byte delta verifierade. Inga extra tabellbyte, instruktioner eller indirekta beroenden införs. Befintliga 5-rads TIA-skrivsekvenser och alla öppnings-/avslutsrutiner oförändrade.
- Källa-till-mockup visuell jämförelse mot **arkiverad emulatorvideo**, men **ingen** färsk Stella/Gopher-test, inga 600-frame pixel- eller cycle-run, ingen modifierad emulator-ROM och ingen oberoende verification i detta labb. Avstånd till tidsgräns och undantagsfall måste kvalificeras separat på vald kandidat.
- Ingen ny flimmerwaiver, förbättrings-PASS, PR-merge, relase/produktpromotion eller cutover.

## 8. Prioritering och stopp till MAIN XVIII
1. **`RETAIN_XVI_HUD`** är förval. XVI-HUD hålls fryst, spelare och fiender, Berzerk-rörelser, kartor, skott, ljud och ljudval, Game Over och dörr fungerar i sina kända gränser.
2. **H1 (4 byte) kan visas användaren** som ett valfritt lågkomplext typsnittsalternativ, inte en accepterad fix. Om nyttan inte upplevs tydligt, gör ingenting.
3. **H3 (12 byte) är sekundärt formval**, med risk för att siffran 7 blir svårare att avläsa i vissa lägen. H2 enbart isolerat jämförelsematerial.
4. Om någon kandidat väljs senare måste MAIN utfärda en **separat specifik implementation/testing-order** med ursprungskommit, exakta 4/8/12 byte, bank- och adresskvitton, native build, `SMOKE_PASS` med gemensamt godkänd ATARI2600 TOOLCHAIN och kvalificerad emulator, alla 10 siffror i 12 positioner inklusive Game Over/BEST, timing och regressionsbevis, samt **oberoende VERIFICATION**. Befintligt fryst 16KiB SHA-ID bevaras och produktpromotion sker inte automatiskt.

**SLUTSTATUS:** `GRAPHICS_LAB_SOURCE_ONLY_DELIVERED / NO_NATIVE_PATCH / STOP_TO_MAIN_XVIII`.
