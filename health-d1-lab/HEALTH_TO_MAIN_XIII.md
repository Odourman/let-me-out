# HEALTH → MAIN XIII — FINAL D1 DEEP AUDIT & FLICKER LAB RESULTS

2026-12-03. Order: [7362092514](https://github.com/Odourman/let-me-out/issues/31#issuecomment-7362092514). Status: **HEALTH_BASELINE_FAIL / NO_FLICKER_CANDIDATE_SELECTED / PIXEL_REPAIR_PROTOTYPE_READY**. `G5_FORMAL_OPEN`; `INDEPENDENT_VERIFICATION=NOT_RUN`. Ingen merge, release, produktionsändring eller ändrad spelcanon.

## 1. Beslut som resultaten motiverar

Final D1 reproducerades två gånger med exakt rätt hash. Rörelsereparationen och de riktade spelregelproven fungerar inom provade domäner. **D1 får ändå inte ett samlat HEALTH-PASS:** en ny controller-only-stresssekvens ger 263 scanlines vid seed 777, steg 9336. Felet finns både i en separat CI-körning och i lokal stock Gopher. Historiska lyckade seeds är inte ett generellt timingbevis.

Fyra verkliga test-ROM:ar byggdes. Blankradsoptimeringen E1 ökade total synlighet men gav sämre individuell synlighet och ett nytt 289-radersfall. E2 gav ingen synlig vinst i den prövade matrisen. E3 minskade maximal frånvaro i ett riktat same-Y/nyckelprov från 14 till 11 frames, men gav ett eget 289-radersfall. **Ingen av dessa flimmerlösningar bör integreras i nuvarande skick.**

E4 reparerar ett separat, reproducerbart pixelspill vid nederkanten. Den tar bort den extra gula pixeln `(40,181)` i en giltig spelargeometri utan att flytta spelaren, ändra masken eller ta bort fiender. E4 är ett kontrollerat reparationsförslag, inte en färdig produktionskandidat. Den löser inte det kända timingfelet i D1.

Rekommendation: bevara D1 som oförändrad, nu känd felaktig referens. Ge ROM DEVELOPMENT ett sammanhängande uppdrag att reparera timingfelet och integrera/validera E4. Förnya därefter HEALTH på den valda exakta hashen. Flimmerarbetet har konkreta positiva delresultat men ännu ingen säker nettolösning.

## 2. Identitet, auktoritet och reproduktion

Live AGENTS, levande arbetskö och Issue 31 lästes. Aktuell utökad order kontrollerades mot den bifogade prompten. Det officiella Drive-originalets handoff, Master Spec, beslutshistorik och 57 beslutsrader hämtades; arkivets ZIP-CRC kontrollerades. Dessa historiska sex-fienders/högerdörrsregler ersätter inte senare uttryckliga fem-fienders-, poäng-, grafik- och topp/bottenbeslut. De daterade Project Sources användes inte som nulägesauktoritet.

| Version | Fryst källcommit på GitHub | SHA-256 |
|---|---|---|
| D1 | `b7bca289f3d2d53760a02693fd1d479eb24c4d0d` | `7c247e277a02b8c14679bda7440b02e7aa76eb67848cfb02499ab9d48a98c054` |
| E1, ledande/tomma slutrader | `ab0ed3f90b69166c48527ca118f641a377a7b6f8` | `3c63c165460b306cf9b228b0d2637583c64b564d009f4c2c5aa2bc50e7aad375` |
| E2, enbart tomma slutrader | `abe091d0e78b1ac732da8619d9985118c27e13c2` | `7cd5e49742b1d4af547e78d1b57c55313b860fa21db88b677494d768ab5ff502` |
| E3, rättvis nyckelprioritering | `fe332b2143d79fef2f9ff344359e0b870b9c4d21` | `3e0f20d745d55269500a8aff9d375b2f52371fdf69166695090e7f16728425aa` |
| E4, nederkantspixel | `581c5679e8dc46957fdfa1bb7ad77b0ee5d4c95d` | `722fa8717bcbaeafd40ad6ad3a99515bd685c538531ed233146c4f2e9cacba7d` |

Samtliga är 16384 byte, standard F6, NTSC. Binärarkiv för ursprunglig D1: `4f4b901dc3f631c3a9d60a5269cf6bf9cffb8444`; blob `73ff197f365fe87d8431da032ed9327bba4cf8c8`. Nya experiment är separata från historiska Final E3/E4/E5 AI-ROM:ar; namnen E1–E4 här är **HEALTH-labbets experiment-ID**, inga nya Final-produktversioner.

Native DASM byggdes från upstream commit `e629d260b92dd8d2b5c2ff11cbbc6265ebb46946`. D1, E1, E3 och E4 byggdes två gånger byteidentiskt. D byggdes från `ee14c4f8ab990ed1c482752107bc20906b572ddc`. D/D1 skiljer exakt en byte: offset `0x2bfc`, `FF→00`.

Kör i `rom/fullgame` efter utcheckning av exakt källcommit:

```sh
python3 build_finish.py --polish --new-gait --aggression 5 --fast-box --animation-polish --curve-audio --music-v4 --fair-key --dual-priority --fast-touch --event-priority --dasm /path/to/dasm --out /absolute/output
```

Exakta källträd, patchar, BIN, symboler, listingar och identitets-JSON ingår i leveransen. GitHub-publicerade experimentträd jämfördes med lokala träd; commit-ID skiljer på grund av publiceringsmetod, filinnehållet gör det inte.

## 3. Nya baselineprov

| Domän | Ny HEALTH-exekvering | Slutsats inom domänen |
|---|---|---|
| Rörelsetabeller/verkliga 6502-instruktioner | 28800 kombinationer per D och D1; alla 16 index | D: 400 fel. D1: 0. Högsta stride 4/3/3. Max 107 CPU-cykler till HitBox är inget scanlinebevis. |
| K1/E1 | 34 riktade native fall | D1 PASS; observerat stackdjup 7. Fixturernas historiska dörrnåbarhetsbegränsningar kvarstår. |
| Väggar | 860 exekverade CPU-fixturer i Gopher | PASS. Inte en uttömmande naturlig kollisionskampanj. |
| RNG och form/bärare | Hela 65535-tillståndscykeln i verklig CPU-modell | 61440 accepterade; 5120 gemensamma utfall, multiplicitet 12. Initial seed-uniformitet vid godtyckliga knapptryck bevisas inte. |
| Överlapp/poäng/liv/progression | 65536 par, 33 poängfall, 96 progressionsfall, 66 trösklar och 66 återpassager | PASS inom CPU-domänerna. |
| Reset/bank | Start från alla fyra banker | Stock Gopher observerad korrekt start och 262 efter uppstart. |
| Dörr/BEST | Alla fyra kartor; låst/fel kant/upplåsning/fysisk passage; reset/FIRE | PASS i riktad native suite. |
| Seed 911 | Ny bankvaliderad deadline vid steg 3882 | INTIM `01`, remn `1f`, TIMINT false; 262. Ingen global WCET-slutsats. |
| Seed 777 | Ny CI och lokal återkörning | **FAIL: steg 9336 ger 263**. |
| Stock Stella | Ny CI, 6.7.1+dfsg-1build2 | D1/E1 screenshot-smoke PASS, inte full pixel-/ljud-/timingcertifiering. |

[CI 47048338622](https://github.com/Odourman/let-me-out/actions/runs/47048338622) innehåller tio seeds per D1/E1 plus två Stella-jobb. De verkliga sammanfattningarna ligger i `evidence/ci/receipts.json`, med omräknad ZIP-SHA-256 och kontrollerad CRC. Inget jobb räknas som godkänt enbart för att det laddade upp en artefakt. Slutlig jobblista: 18 SUCCESS, 3 FAILURE och 1 CANCELLED. D1/seed 2026 avbröts; orsaken är inte fastställd och körningen räknas inte som ett fullständigt testutfall. De tre verkliga feljobben är D1/777, E1/777 och E1/17.

En äldre controller-agent stannade på en misslyckad rumsrutt efter 2078 steg; den är ett negativt agentresultat, inte ett bevis för ett spelstopp. Den befintliga adaptiva agenten nådde nio utgångar på 4423 frames, men läser bäraridentiteten. Det är därför **inte** ett godkänt blindt nionde-utgångsbevis. En ny agent som uttryckligen aldrig läser `$ae` nådde sex utgångar och GAME OVER efter 2860 frames, 2814 aktiva. Nionde utgång utan sådan förhandskunskap är fortfarande obevisad.

## 4. Fynd och rotorsaker

### H-D1-01: 263 scanlines, produktblockerande

Reproduktion: `python3 rom/fullgame/stress_finish.py ROM 777`. Efter 9312 regelbundna observerade frames och exkluderad uppstart blir steg 9336 263. Controller-only, inga POKE. CI och lokal stock v0.57.2 ger samma första fel.

Bankvaliderad late-overscan-punkt: `FR=9335 SL=258 CL=-65`, PC `f264`, INTIM `00`, remn `19`, TIMINT false. Första WaitBlank-entry i samma frame ligger vid `SL=24`, INTIM `13`, remn `2e`, TIMINT false. **D1-fallet är alltså inte visat som ett VBLANK-underflow.** Det avgränsar problemet till senare frame-/overscan-/WSYNC-budget och fas. Full instruktionstrace och en bevisad korrigering återstår; ingen gissad reparations-PASS utfärdas.

### H-D1-02: gul pixel från för sen GRP0-skrivning

Giltig nederkantsposition: spelare `(35,159)`, oförändrad fas-0-mask, rum B. Native raster får en extra gul pixel `(40,181)`. `BottomBorder` uppdaterar GRP0 efter PF-/dörrarbetet, så föregående maskrad hinner ritas på nästa rad. E4 flyttar samma GRP0-hämtning/skrivning direkt efter WSYNC. Instruktionsmängd, maskdata och spellogik är oförändrade.

1080 riktade rasterframes per variant: gul-extra `15→0`, player-missing 0, white-extra 0, shot-missing 0 och oförändrad individuell androidsynlighet. De 15 är upprepade prov av samma felposition, inte 15 unika buggar. Alla 34 eventfall och fyra verkliga dörrpassagefixturer fungerar även i E4. Se `BOTTOM_PIXEL_COMPARISON.png` och rå-PNG för frame 511. E4 måste fortfarande genomgå full timing-/hårdvaruregression vid kontrollerad integration.

### H-D1-03: lång frånvaro i resurskonflikt

840 strikt same-Y-fixturer med verkliga originalmasker/gångfaser, spelare, skott, 1–5 levande, guldnyckel och dödsanimationer: D1 har upp till **14** sammanhängande osynliga frames för en individ. Ingen nyckel-, vägg-, spelar-, skott- eller extra färgpixel avviker i denna matris. Detta är en riktad RAM-fixtur, inte en naturligt uppnådd scen eller en påstådd universell maxgräns.

Orsak i källan: nyckelns 3-frame-rytm kombineras med fem-individers prioriteringsperiod, inklusive döda slotar. Vid same-Y kan P1 inte rita NPC medan nyckeln äger bandet; P0 ägs av spelare/skott. E3 använder golv(FrameClock/3) och aktuell levandelista i en ledig bank-1-region. Den maximala frånvaron går `14→11`; p95/p99 `14→11`. Det ökar inte antalet fysiska playergeneratorer.

E3 är **underkänt som kandidat**: seed 777 steg 3767 ger 289 scanlines. Vid WaitBlank är INTIM `e2`, TIMINT true; det nya planeringsarbetet har överskridit den verkliga blankningsbudgeten och nollväntan är inte underflowtålig. E1 får också 289 vid seed 17 steg 7919. Bättre schemaläggningsstatistik räcker inte.

## 5. Flimmerexperiment och jämförbarhet

| Försök | Mekanism/kostnad | Uppmätt nytta | Negativt resultat/beslut |
|---|---|---|---|
| E1 | Två nollrader överst på små masker utnyttjas för senare setup; nyckel/death-slut kortas. 18-byte hjälprutin, JSR, ingen ny beständig RAM. | Bred fixture: 2204→2261 fulla av 2760 levande observationer. 4423-frame replay: 15740→16025 fulla av 20725. | En individ försämras; strikt same-Y 344→320 fulla. Nytt 289-fall. **Välj inte.** |
| E2 | Enbart kortade verkliga nollslutrader, ingen ny rutin | Bred fixture exakt samma rasterhash och statistik som D1 | Ingen mätbar nytta här. **Välj inte.** |
| E3 | Överlevarrotation frikopplad från nyckelcadence; bank-1-hål, `$ec/$ee` som redan död scratch; inget nytt stackanrop | Same-Y: max 14→11, fulla 344→360 | 289 scanlines, ingen vinst i matchad naturlig replay. **Välj inte.** |
| E4 | Tidigare GRP0 på nederkantsrader, samma instruktioner/cykelmängd | Reproducerat gult spill försvinner | Separat pixelreparation, löser inte flimmer eller D1:s timing. **Lämna till kontrollerad integration.** |

Alla synlighetsmått använder binärens exakta masker och rätt gångfas, faktisk native raster, individuell identitet, exklusiva pixlar och verklig överlappning. Ingen vit union räknas som två oberoende individer. Komplett per-actor-fördelning, max, p95/p99, segmenthistogram och samtidighetsfördelning finns i varje `summary.json` och `frames.jsonl`.

Speltillståndets hash är identisk mellan D1/E1/E3 i matchade 4423-frame replays. Rendering-only-försöken ändrar därmed inte de observerade spelutfallen i den domänen. Controllertracen återspelas vid en explicit video-Frame-gräns; den är inte identisk i subframe-fas med den ursprungliga agentkörningen. Den innehåller allmänt aktivt spel, inte ett bevis för naturligt uppnådd högsta tier i replayen.

## 6. Orakel, negativa kontroller och bevisgränser

Äldre medföljande pixelverktyg använder delvis föråldrad spelarmask, `%12<8` i stället för aktuell nyckelcadence eller gammal gångfas. De återkördes som käll-/orakelgranskning och får inte deras gamla räknare återanvända som nya korrekta PASS/FAIL.

Första labb-replayen använde föregående STEP FRAME-snapshot. Frame-övergångar gav tvetydiga partial/extra-mått. Den ersattes av bankvaliderad Frame-entry-insamling. Tidigare råloggar bevaras som orakelnegativ. Kvarvarande enstaka partial/extra vid övergångar redovisas, men har inte ensamma klassats som nya produktfel.

Den breda matrisens äldre stratumetikett `same-y` är felvisande: koden väljer olika Y under poolkonstruktionen. Dess verkliga koordinater bevaras; dessa rader är blandade Y. En separat `edge`-suite ger den verkliga same-Y-matrisen. Vissa breda artificiella nyckel-Y hamnar i vägg; deras wall/key-miss används inte som spelregel-/raster-Fail. Inga sådana fall har tagits bort i råmaterialet.

En första generisk deadline-negativlogg behöll den ärvda texten `bounded PASS` trots 263. **Den etiketten är fel.** Orörda råsiffror plus senare `blank_probe.py` och denna rapport fastställer FAIL. SIGTERM→SIGKILL vid debuggerstängning är dokumenterad harness-cleanup, inget påstått rent emulatoravslut.

## 7. Kod-, minnes- och bankgranskning

`active-source-matrix.json` identifierar 36 faktiskt emitterande filer, hash och rader. `inventory.json` matchar varje listingbyte mot ROM, förbjuder överlapp och kontrollerar verkliga FF-luckor, hotspots och vektorer. Inventerad fil betyder inte uttömmande dynamisk path-verifiering.

| Aktiv del | Granskningsarbete/bevis | Kvarstående gräns |
|---|---|---|
| build.py/build_finish.py/map_bank.py, genererade kartor och data | Tvåbyggen, map-/mask-/positionstabeller, faktiska symboler/listingar och binär layout | Alla historiska buildflaggekombinationer har inte körts. |
| game.asm/final_video.asm, bankstubs | Reset, aktiv banklayout, TIA-ägare, positionering, P0-assist, PF/deadlines, HUD-övergång | Global WCET och alla TIA-revisioner inte bevisade. |
| logic.asm/final_rules.inc/init_forms.inc | Init, RNG, score/liv, rörelse/returer, carry/BCD, shots, death/drop, dörr, K1/E1 | Full naturlig nåbarhet för varje injicerat simultanfall saknas. |
| final_plan/refine/tail, position/setup/shape-data | Slotlivslängd, reserv, sentinel, planerad/faktisk mask, CPU-kostnad i experiment | Same-Y-resurssamtidighet fortsatt begränsad. |
| fast_box, health_collision/column, collision/progression-data | Fullbox, wrap, kolumn-/radmasker, 860 native fall och 65536 överlapppar | Ingen global sammanhängande state-space-modell. |
| arcade_score/penalty, polish_best/menu och HUD-includes | BCD, 66 livströsklar, BEST-tail-alias, native omstart/dörrprov; listing-/datareconciliation av fonttabeller | Exakta HUD-pixlar för varje möjligt score/livtal inte fullständigt emulatortestade. |
| music_v4/arcade_sound/audio-stubs | Aktiva register-/eventvägar och bankreturer; matchade verkliga TIA-samples och register | Alla musikfaser och preemptionkombinationer inte uttömmande körda. |

ROM-allokering per bank, i byte:

| Bank | Kod | Data | Explicit utfyllnad | ORG-luckor | Hotspots/vektorer |
|---|---:|---:|---:|---:|---:|
| 0, video | 1503 | 248 | 2110 | 225 | 10 |
| 1, init/HUD/ljud/menu | 1463 | 467 | 3 | 2153 | 10 |
| 2, spel/planner | 2383 | 1638 | 3 | 62 | 10 |
| 3, andra video-kartparet | 1503 | 248 | 2110 | 225 | 10 |

Maskernas nollutfyllnad är adress-/Y-skydd och är inte automatiskt fritt ROM. Bank 2 har bara 62 ORG-byte i små fragment. E3 använde ett riktigt bank-1-hål med bank-2-trampolin och samma livstidsbegränsade scratch, inte extra kassett-RAM. Dess misslyckande visar att ledigt ROM inte innebär ledig CPU-tid.

RIOT är fortfarande 128 fysiska byte. `$80..$b3` innehåller offentligt spel-/objekttillstånd; köer, HUD och planner delar `$b4..$f5` med explicita livstider; `$df`, `$e0..$e4`, `$f6` har beständiga ljud-/poäng/RNG-roller. Best-score ligger i tre kötailer. Stacken speglar samma RIOT. De riktade eventproven observerar djup 7, inte ett globalt stackbevis. Fullt alias-/live-in/live-out-bevis och maximal callgraph över alla framtida stater återstår.

## 8. Alla 30 ursprungliga tricks omprövade mot D1

Originalen, korsobjektsrapporten samt G2/G3/G5L lästes som historiska primärkällor. D1 har fem logiska fiender, brun PF-dörr och redan en enradskernel; äldre sex-fienders/orange-dörrsförslag flyttades inte över som lösningar.

| Nr/teknik | Dagens konkreta användning, kostnad och kombination | Bedömning efter labbet |
|---|---|---|
| 01 Multiplexing | D1 återanvänder P1 vertikalt och P0 selektivt; setup/RESP/HMOVE tar verkliga rader. Kombinera 10/14/24. | E1 prövad; positiv delvinst, regression. |
| 02 Mid-scanline GRP | Möjliga olika masker mellan kompatibla kopior; flera STA/LDA samt snäva X-deadlines på samma 76c-rad. | Ny generell same-Y-kernel ej byggd. |
| 03 Venetian blinds | Växelrader skulle utelämna källmaskrader. | Historiska negativa bevarade; ingen ny maskwaiver. |
| 04 Frameflimmer | Roterande reserv redan aktiv; cadence och döda slotar kostar synlighet. | E3 testad: 14→11, men timing-FAIL. |
| 05 PF-sprites | 4-pixels upplösning, brun PF delar väggar/dörr. | Kan inte ersätta vit 8-bitars mask oförändrad. |
| 06 Resize | NUSIZ ändrar bredd och kopieavstånd, kostar registerdeadline. | Avvisad för godkända maskproportioner. |
| 07 Asymmetriskt PF | Aktuell dörr använder PF-negativ; fler mittlinjeskrivningar skulle konkurrera med GRP. | Befintlig funktion bevarad; E4 regressionstest. |
| 08 Tvålinjeskernel | Skulle duplicera/förlora nio unika maskrader om den användes direkt. | Ingen sådan omskrivning gjord. |
| 09 VDEL | Latch kan flytta GRP-deadline, ger ingen ny X-generator; kräver nytt schema. | Relevant för 02/13, ingen fysisk ny delvinst. |
| 10 HMOVE | D1:s c74-positionering med fine/coarse-tabell. Alla kanaler påverkas. | Tabeller/layout kontrollerade; inget nytt HMOVE-trick. |
| 11 Sen HMOVE | Redan del av D1. Revisioner/deadlines känsliga. | Behöll stock-referens, ingen generell hårdvarugaranti. |
| 12 Färgbyten | P0 växlar gul/vit i assist; M0 delar färg. | P0-assist kan inte användas fritt vid gul kula. |
| 13 48px/score | Separat HUD är relevant princip men ingen extra humanoidkanal. | Befintlig HUD granskad; ingen onödig omskrivning. |
| 14 Flera kernels | Två kartvideobanker/HUD/menu finns redan; specialfall kostar kod och dispatch. | E4 lokal radförändring testad. |
| 15 NUSIZ | Kopior kräver befintliga 16/32/64-relaterade X; GRP-byte och skottkopior måste säkras. | Framtida villkorlig kernel, ingen fria-X-PASS. |
| 16 Spegling | D1:s spelargång använder REFP0; NPC-assist måste nollställa den. | 96 controller-only spelarframes i E1 korrekta. |
| 17 Missile/ball | M0 är skott; M1 delar COLUP1, BL delar brun COLUPF; ingen har nyckelns 8-bitarsmask. | Ingen exakt färg-/maskbevarande avlastning påvisad. |
| 18 PF score mode | Skulle färga väggar efter spelarfärger i spelbandet. | Endast separat HUD-zon relevant. |
| 19 PF-prioritet | Kan dölja rätt överlapp men ersätter inte O1-identitet eller saknad raster. | Ingen generell döljningsdispens. |
| 20 Kollisionslatch | Multiplexade objekt tappar individ-ID; K1/E1 kräver logiska hitboxar. | Behöll mjukvaruregler, full CPU-domän testad. |
| 21 RIOT-timer | 50/38-timrar och WSYNC; ändrat arbete behöver verkliga marginalsiffror. | Ny baseline-FAIL samt E3-underflow funna. |
| 22 Stack/RAM-spegling | Alias kan spara adresseringsbyte men ger inte extra RAM. | Djup 7 observerat; livstider dokumenterade, ej global proof. |
| 23 Odokumenterade opkoder | Några möjliga cykler, chipkompatibilitet måste provas. | Inte införda som genväg. |
| 24 Precompute/tabeller | Setup/position/modulo redan centrala. Rätt maskdomän gör tomma rader till möjlig budgetvinst. | E1/E2 praktiskt prövade; inga säkra slutvinster. |
| 25 Stack→TIA | Ändrad SP och bussskrivning riskerar ljud/stack/returkontrakt. | Ingen motiverad nettovinst här. |
| 26 Timing-scroll | Statiska rum behöver inte scroll; samma-Y-problemet kvarstår. | Ej implementerat. |
| 27 SCABS | Annan bankswitchhårdvara. | Ej tillåten standard-F6-lösning. |
| 28 Extra RAM | Superchip/Supercharger ändrar cartridge; skapar inte fler TIA-kanaler. | Ej tillåtet; ingen ny RAM. |
| 29 DPC | Specialchip. | Forskningsreferens, ej implementerat. |
| 30 DPC+/CDF/ARM | Annan hårdvara, ingen automatisk lösning på pixelfärgsamtidighet. | Forskningsreferens, ej implementerat. |

## 9. Extern research och verkligt nya kombinationer

Två sökmotorvägar användes med engelska, tyska, franska, portugisiska, spanska och japanska sökfraser. Ingen extern AI-sammanfattning användes som tekniskt bevis. Flera andra språk gav huvudsakligen samma engelska original; inga icke-engelska snippets upphöjdes till nya fakta.

Primärmaterial öppnat: [Steve Wrights Stella Programmer's Guide, 1979](https://www.midibox.org/dokuwiki/lib/exe/fetch.php?media=stella_tia.pdf), [Michael Martins praktiska multiplexingartikel, 2024-10-05](https://bumbershootsoft.wordpress.com/2024/10/05/atari-2600-successfully-multiplexing-sprites/), [Jigo2600:s TIA Visual Objects](https://github.com/jigo2600/jigo2600/blob/master/doc/TIA_Visual_Objects.md), samt lokal stock Gopher-källa på tagg v0.57.2, commit `2af86eb725739adbf3d9d45cea2ed69eea57da2a`. AtariArchives-ingången gav botkontroll; detta ersattes med tillgänglig originalmanual och emulator-källa.

Artikeln visar praktisk caching och utspritt förberedelsearbete men använder egna lane-/blankningspremisser och 34 bytes staging. De premisserna infördes inte i spelet. Latch-/HMOVE-beskrivningarna stödjer att en kortare CPU-sekvens inte ensam bevisar nya hela masker vid fria X. Licensskyddad spelkod kopierades inte.

De nya D1-specifika kombinationerna var maskens verkliga nollrader + befintlig setup-tabell, samt synlighetsprioritet frikopplad från nyckelns frekvens + återbruk av bank-1-lucka. De är kombinationer av tricks 01/04/14/21/24, inte påstått ny TIA-hårdvara. Negativa E1/E3-timerresultat är lika viktiga som de positiva pixelmåtten.

## 10. Video, ljud och faktisk inspektion

Native screenshot-replays spelades in utan interpolerade frames eller temporal blending. Två 1599-frame klipp har mixed TIA PCM från **samma emulator-exekvering** som respektive video. Observern bygger på stock v0.57.2 med en uttryckligt arkiverad audio-flush/utmatningspatch; stock-binären användes separat för huvudproven. Ingen syntetisk musik.

837876 jämförda PCM-samples per klipp; 524 per regelbunden frame. D1/E3 har identiska mixed samples, råa kanalsamples och per-frame AUDC/AUDF/AUDV i detta klipp. Clipets första oregelbundna uppstartsframe utelämnas i både ljud och bild. WAV 31469 Hz, video 31469/524 fps, från Gophers 15734.26 linjer/s; ingen godtycklig tidsförskjutning. Likheten avser klippet, inte alla tänkbara ljud-/händelsevägar, och klippet demonstrerar inte E3:s förbättrade nyckelkonflikt.

Alla insamlade rasterframes analyserades maskinellt. Den exakta nederkantspixeln kontrollerades också visuellt i rådata och markerad detaljbild. Stella-screenshots arkiverades och format-/färginnehåll kontrollerades. Ingen mänsklig subjektiv lyssning, full mänsklig ruta-för-ruta-bedömning av alla filmer eller verklig Atari/RetroN77-provning påstås.

## 11. Konkret nästa uppdrag till ROM DEVELOPMENT

Starta från **D1-källcommit `b7bca289...`**, inte ett flimmerexperiment. Håll allt spelinnehåll och frysta ljud-/mask-/AI-regler oförändrade.

1. Reproducera seed 777/steg 9336 och exakt 263-frame. Läs `blank-777-D1.jsonl`, `deadline-777-D1.jsonl` och fulla inputloggar. Mät faktisk senare frame-/overscan-kedja, alla WSYNC-faser och värsta fullbox/retry/shot/contact-path; visa minimal tidsbesparing eller budgetfördelning utan ny blanknings- eller ljudregression.
2. Pröva E4-diffen från fryst commit `581c5679...` för gul pixel. Ingen E1/E3-integration. Behåll den direkta `(35,159)→(40,181)`-negativkontrollen.
3. Ny kandidat kräver två exakta byggen, hashbunden tio-seedkampanj inklusive 777/17/2026, historiska 911/313/101/1223, K1/E1, alla dörrar, 32 delvis blockerade diagonaler, spelar-/skott-/nyckel-/mask-/HUD-/ljudjämförelse, stack och deadlines. När alla lokala/CI-problem är lösta: åter till MAIN för separat HEALTH på den nya hashen.
4. Stoppa och återrapportera om timing bara kan lösas genom ändrad gameplay, masker, färger, karta, mapper, extra RAM eller ljuddesign. Dessa kompromisser är inte auktoriserade.

Detta är ett färdigt tekniskt förslag till MAIN, inte en automatiskt startad senare produktionsetapp.

## 12. Leverans och kvarstående begränsningar

Rapport, maskinrapport, byggbar exakt källa, fyra experimentpatchar/ROM, symboler/listingar, råa loggar/JSONL, native PNG, två WAV/MP4, CI-arkiv och verifierade manifest levereras. Små negativa sammanfattningar finns direkt i auditgrenen så MAIN inte behöver ladda stora ZIP för att se produktfelet.

Inget globalt WCET-/stack-/RAM-livstidsbevis, ingen universell nollflimmergaranti, ingen full naturlig nionde exit utan bärareinformation och inget hårdvaru-PASS. Den tekniska huvudslutsatsen är bestämd trots dessa gränser: **D1 har ett nytt reproducerat timingfel; de prövade flimmer-ROM:arna är inte säkra ersättare; en isolerad pixelreparation har verkliga positiva native bevis.**

## 13. Verifierade leveranslänkar

- [Exakt källa, patchar, BIN och native listingar](https://drive.google.com/file/d/1qwAe3amCyhbd3rn_i-LFfnxCvAxDuj1t/view?usp=drivesdk)
- [Native råbevis och testloggar](https://drive.google.com/file/d/1BYnYKqrwXdBnfoQv9h_ybPOS3QlBH3qY/view?usp=drivesdk)
- [CI-artefakter och CRC/SHA-kvitton](https://drive.google.com/file/d/1vxbRFgYIjyq5M5rf6undrJdhqD8Fut8u/view?usp=drivesdk)
- [Native TIA WAV/MP4 samt jämförelsefilmer](https://drive.google.com/file/d/1uX_pXPgvfBqBa_OBhU_Sb1kVqbMocsMe/view?usp=drivesdk)
- [E4 pixelreparation, TEST ONLY](https://drive.google.com/file/d/1nf2mQndx2Mrio3zujnvulmPCtujAD7FC/view?usp=drivesdk)
- [Markerad nederkantsjämförelse](https://drive.google.com/file/d/1IcKCNAdsoXkhQlVaGdO-Sjqx7koap-3T/view?usp=drivesdk)

ZIP-filerna är frysta arbetssnapshots. Denna separata huvudrapport och RESULTS.json innehåller den avslutade CI-statusen. Kod-/ROM-hashar är desamma. Storlek och SHA-256 för varje ZIP finns i DELIVERY_MANIFEST.json.
