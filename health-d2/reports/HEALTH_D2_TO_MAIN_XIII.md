# LET ME OUT! - HEALTH D2 till MAIN XIII

2026-12-03. Order: https://github.com/Odourman/let-me-out/issues/31#issuecomment-7372127070

**HEALTH_D2_FAIL_DIRECTED_VBLANK · D2_REPAIRS_CONFIRMED_IN_TESTED_DOMAINS · FLICKER_TRIAL_NOT_READY**

D2 reparerar det tidigare seed-777-felet i overscan och den gula nederkantspixeln i de återkörda domänerna. Den nya granskningen har samtidigt hittat ett separat, kvarvarande VBLANK-underflow i oförändrad D2. Fallet reproduceras också i D1. Det är ett riktat prov med geometriskt giltiga, injicerade startpositioner; naturlig nåbarhet är inte bevisad. Det ger inte grund för att kalla alla vanliga spelomgångar felaktiga, men hindrar ett generellt timing-PASS och ett budgetgodkännande för ny flimmerkod.

Inga nya flimmer-ROM:ar har byggts eller integrerats. Alla tabeller och algoritmer nedan är offlineanalys. D2 och D1:s produktionskällor är oförändrade. Formell status förblir **G5_FORMAL_OPEN**, **INDEPENDENT_VERIFICATION=NOT_RUN**. Denna HEALTH-granskning är fristående från D2-utvecklarens självtester och ersätter inte separat VERIFICATION eller fysisk hårdvaruprovning.

## 1. Identitet, auktoritet och verktyg

| Objekt | Exakt identitet |
|---|---|
| D2 källkod | `c0dd2241a5589a8d79cd016963fa309b7666c96f` |
| D2 utvecklararkiv | `66478fc4c4d1fcdc10a1df4e83d409996e11b541` |
| D2 ROM | `55ca3e615b7f21237c038da0dda990fe4b371c091e516d05bea957adb57c67e7` |
| D2 Git-blob | `a49e7c6969d721f93827a24eca2abd49ac3a9a14` |
| D1 källkod | `b7bca289f3d2d53760a02693fd1d479eb24c4d0d` |
| D1 ROM | `7c247e277a02b8c14679bda7440b02e7aa76eb67848cfb02499ab9d48a98c054` |
| Format | 16 384 byte, NTSC, vanlig F6, ingen extra kassett-RAM |
| Ny separat Stella-CI | commit `987f16b3e5dc9d5b3995ec21216194a48aaf55b7`, run `47067589339` |

Live AGENTS.md, aktuell arbetskö, hela MAIN-ordern, utvecklarens D2-rapport och föregående HEALTH D1-rapport vid `cc96d41d4ab63a299b2809bc695e23f285e9310d` har kontrollerats. Project Sources V9 används som daterad navigation. De ursprungliga 30 tricksen, korsobjektsstudien och D1-labbets experiment används som rådgivande underlag; deras historiska sex-NPC/orange-dörrspremisser införs inte i D2.

Native DASM från upstream `e629d260b92dd8d2b5c2ff11cbbc6265ebb46946`; stock Gopher2600 v0.57.2, binär-SHA `801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da`; py65 1.2.0 för verkliga ROM-instruktioner utan TIA; stock Stella `6.7.1+dfsg-1build2` i ny Ubuntu 24.04 Actions-körning. Emulatorer körs med isolerade profiler.

## 2. Resultat och evidensnivå

| Kontroll | Resultat | Evidens |
|---|---|---|
| Två nya D2-byggen | PASS, byteidentiska, rätt SHA | Nya native DASM-körningar |
| D1 negativ seed777/steg9336 | 263, reproducerat | Ny stock Gopher |
| D2 samma seed, 10 000 steg | 9 977 kontrollerade ordinarie frames, alla 262 | Ny stock Gopher; första 23 steg undantagna enligt samma historiska stressprotokoll |
| Separat CPU-budgetkampanj | 48 720 steg; 10 161 fasprover; inga av de kontrollerade 5 151 frameutfallen avviker | Nya controllerstyrda körningar; frameutfall samplas, inte kontroll av varje mellanliggande frame |
| D1/D2 modular AABB | 65 536/65 536 samma beslut | Verkliga instruktioner vid båda predikatens call site |
| D1:s rörelsefix | 28 800/28 800, alla 16 riktningsindex | Ny CPU-körning, 12 tiers, båda lägen, 60 faser, fem individer |
| Nederkant | D1 24 extra gula pixlar; D2 0 extra/0 saknade | 448 nya native rasterprov per ROM |
| K1/E1, död/pickup/exit/BEST/poäng | 34 riktade fall PASS | Nya injicerade fixtures och verkliga indata |
| Delvis blockerad diagonal | 32/32 PASS | Nya fyra-kartsprov med verkliga diagonala indata |
| RNG, form/bärare | 65 535 RNG-tillstånd; 5 120 kombinationer med multiplicitet 12 | Ny CPU-körning av verklig kod |
| Poäng/progression/extraliv | 33/96/66 trösklar + 66 återpassager PASS | Ny CPU-körning |
| Stack | Största observerade djup 7 i 34 händelseprov | Ny native SP-bevakning; ingen global stack-WCET |
| Strikt same-Y | 840/840 med 262, noll extra vit/gul/guld, saknad spelare/skott/PF = 0 | Ny stock Gopher-rastermatris |
| Flimmer i samma matris | Oförändrat: 344 kompletta masker av 2 040 tillfällen; maxfrånvaro [14,14,14,8,4] | Ny mätning, ingen flimmerförbättring |
| Ljudhändelser | 65 steg, boot 40 + 64 x 262; cue-prioritet/reset/restart PASS | Ny stock Gopher, logiskt ljudtillstånd; ingen ny PCM-inspelning |
| Stella | Native rätt ROM, ny start/joystick/skott/screenshot-körning PASS | Ny Actions-körning; sju PNG, första svart, sex visar spelet |
| Tät utspridd scen, ny fixture | **VBLANK FAIL, 289** | Två separata nya D2-byggen; även D1; se avsnitt 5 |

Budgetkörningarnas seeds/längder: 777/10000, 911/3920, 313/3930, 101/5700, 1223/8170, 17/8000, 2026/3000, 48191/3000 och 92371/3000. Var tionde ordinarie frame fasprovas, med tätare fönster runt de historiska vittnena. Menyvägar kan sakna WaitBlank; därför skiljer antalet VBLANK- och overscan-prover. Gamla seed777/steg3767 är uttryckligen med i D2-proverna. Detta är inte uttömmande alla-path-WCET.

## 3. Timingreparation och kollisionsoptimering

Source-diffen mellan D1 och D2 är avgränsad till inline-predikatet i NpcOverlapLoop och tidigareläggningen av P0-skrivningen i BottomBorder. Bankdiffen är 24/0/619/24 byte inklusive omlokaliseringar. Bank 1, HUD/musikbank, är byteidentisk. Timervärden och persistent RAM har inte ändrats.

Inline-predikatet prövar samma unsigned modulara villkor:

`((TX - NX[x] + 7) & 255) < 15 && ((TY - NY[x] + 8) & 255) < 17`.

Den nya jämförelsen kör både D1:s faktiska JSR/carry-normalisering/RTS/branch och D2:s faktiska inlineväg för samtliga 65 536 relativa X/Y-par. Beslut, slutligt A, X, Y, SP och RAM utanför gamla JSR:s stackskrivningar stämmer. **Carry är avsiktligt olika**, inte bitidentisk: gammal träff C=1, ny träff C=0; gammalt icke-överlapp C=0, nytt C=1. Källans efterföljande DEX/BPL använder inte carry; CPX eller explicit SEC/CLC/CMP återdefinierar den innan relevant aritmetik. Retry-vägen återställer motsvarande flaggberoenden; Touch börjar egna jämförelser. Den gamla Overlap-rutinen är inte aktiv i EVENT_PRIORITY-bygget.

| Predikatväg | D1 cykler | D2 cykler | Antal par |
|---|---:|---:|---:|
| Verklig överlapp | 51 | 35 | 255 |
| X inom, Y utanför | 51 | 34 | 3 585 |
| X utanför | 35 | 18 | 61 696 |

Den här lokala besparingen är 16 eller 17 cykler, inte 132 per kontroll. Omlokalisering och branch-/pagekostnader ingår i körning av de byggda instruktionerna. Den uppmätta hela förbättringen i det specifika retry-vittnet är 132 cykler:

| Steg9336, seed777 | D1 TV SL/CL | D2 TV SL/CL |
|---|---|---|
| WaitBlank | 24/79 | 24/79 |
| Första TryMove | 239/28 | 239/31 |
| TryAnother | 246/-2 | 245/31 |
| Andra TryMove | 246/61 | 245/94 |
| Touch | 254/-20 | 252/40 |
| SkipUpdate | 257/91 | 255/151 |
| Overscan | 258/-65, INTIM00/remn19 | 256/-5, INTIM02/remn1d |
| Frameutfall | 263 | 262 |

Gophers CL är färgklockor; `(2*228 - 60)/3 = 132` CPU-cykler mellan de två Overscan-punkterna. Det är uppmätt overscanmarginal i denna väg. VBLANK-entry är identisk. Ingen global 132-cyklersgaranti eller överflyttad VBLANK-budget utfärdas.

## 4. Faktisk marginal i respektive fas

Gophers RIOT-källa på den använda taggen har lästs och följer timerklockningen. För en ännu inte underflowad TIM64T-timer med INTIM=I>0 och återstående divider R är tiden till första noll `(I-1)*64+R`, till underflow `I*64+R`. För I=0 är noll redan nådd. Efter underflow gäller snabb nedräkning och särskild lässemantik; en hög INTIM då är **inte positiv reserv**. Debuggeravläsningen är passiv, inte en emulerad CPU-läsning av INTIM.

| Nya naturliga fasprover | Minst tid till noll | Tid till underflow | Vittne |
|---|---:|---:|---|
| VBLANK, 5 010 prover | **59 cykler** | 123 | seed911 steg2121; SL39 CL76; INTIM01 remn3b, TIMINT=false; nyckel på golvet, fyra levande |
| Overscan, 5 151 prover | **93 cykler** | 157 | seed777 steg9336; SL256 CL-5; INTIM02 remn1d, TIMINT=false |
| Overscan, endast avläst KeyState=1, 136 prover | 317 cykler | 381 | seed777 steg3758; INTIM05 remn3d |

Alla dessa naturliga fasprover har TIMINT=false vid de avsedda vänteloopsingångarna. Uppstarts-/menyundantag hålls åtskilda. En timer som redan är expired vid HUD efter synliga rader men före nästa TIM64T-laddning räknas inte som ett nytt VBLANK-fel.

**59/93 är observerade minima, inte ett löfte om ledig tid att lägga till.** Vänteloop, läsfas och sista WSYNC måste också behålla sitt korrekta förlopp. Med de nya riktade proven finns dessutom ett faktiskt negativt VBLANK-utrymme, se nästa avsnitt. Därför är inte ens en universell positiv VBLANK-reserv bevisad.

## 5. Nytt isolerat VBLANK-vittne i oförändrad baseline

En kampanj med lagliga 8x9-boxar, fyra levande NPC, golvnyckel, skott, 12 tiers och valda faser stoppades vid första avvikelse: fixture146, efter145 ordinarie utfall. Den hann kartorna A och del av B; den är **inte** ett godkänt fullständigt fyrakarts-/384-fallstest. De tidigare 840 rasterproven omfattar däremot alla fyra kartor.

Den felande scenen har följande initiala data vid en bankvaliderad video-Frame-entry:

| Fält | Värde |
|---|---|
| Karta | B_OPEN_02, index1 |
| Spelare | (72,120), Aim8 |
| Levande NPC0..3 | (32,83), (106,101), (143,60), (144,123) |
| Bärare | individ4, Life4=0; KeyState1 |
| Nyckel | (145,151) |
| Life0..3 / NDir0..3 | 255 / 0,4,8,12 |
| Skott | aktivt, (72,124), Direction8 |
| Tier / Hunt / FrameClock / Quota | 6 / 1 / 0 / 1 |
| Liv / RoomDone / Unlocked | 3 / 0 / 0 |

Separat kartkontroll bekräftar alla sex relevanta boxar som walkable och parvis icke-överlappande. Nyckeln prövas till och med med 8x9-box, striktare än dess egen mask. Högsta tier, väggintrång eller överlappande NPC behövs inte. **Tillståndet är injicerat; en controllerstyrd väg dit är ännu inte visad.**

Två nya processer, en per självständigt D2-bygge, ger vid första WaitBlank `FR26 SL41 CL79, INTIM=e1, remn00, TIMINT=true` och därefter rapporterade289 bildrader. D1 ger samma första fel. En separat kontroll med endast STEP FRAME efter uppställningen och utan fasbrytpunkter ger först föregående normala frame262 och därefter289. Felet orsakas alltså inte av extra debugger-fasbrytningar. Efter det missade nollfönstret är Gophers fortsatta framerapportering oregelbunden; senare120/43 respektive99/109 etiketter i de råa fortsättningsloggarna marknadsförs inte som separata, välavgränsade kompletta spelbilder.

| Separat ny variant | Första fixtureutfall |
|---|---:|
| Exakt scen, D2 build1/build2/D1 | 289 / 289 / 289 |
| Tier0 i övrigt samma | 289 |
| Hunt0 i övrigt samma | 289 |
| Skott flyttat till (72,110) eller (80,124) | 289 / 289 |
| Shot=0 | 262 |
| KeyState=0, aktivt skott, diagnostisk borttagningskontroll | 262 |
| KeyState=0 och Shot=0, diagnostisk borttagningskontroll | 262 |
| Shot=0, Tier0, Hunt0 | 262 |

CPU-körning av exakt D2-planner från Plan till FinalPlanReturn mäter **2 374 cykler**, fem valda P1-objekt, 36 SortScan-iterationer, två PlanRefine-ingångar och fem PlanPosition-iterationer. Samma planner utan skott tar också2 374: skillnaden uppstår senare när skottets extra Position-anrop och WSYNC-fas läggs till. Utan nyckel blir plannern1 796 cykler och fyra objekt. En ren nyckelborttagningsvariant, även utan skott, är en diagnostisk kontroll och inget nytt giltigt gameplaykrav.

Detta avgränsar risken till den befintliga femobjektsplaneringen plus efterföljande skott-/P0-/P1-positionering i VBLANK. Det bevisar inte att en enskild kodrad ensam är hela felet. Timern ligger redan efter underflow vid vänteloopens första inträde. Att göra vänteloopen underflowtålig kan undvika lång nolljakt men räddar inte automatiskt missad 262-radersdeadline.

Reproduktion: `tools/reproduce_budget_fixture.py` med D2 build1 och build2 samt D1. `tools/fixture_variants.py` tar `FIXTURE_PATCH` för de separata kontrollerna. `tools/fixture_no_phase_breaks.py` kör kontrollen utan fasbrytningar. Fullt initial-RAM, ROM-identitet, råa debuggertransaktioner, timer/CPU/TV och bilder ligger i evidenspaketet. `fixture-legality.json` bevarar kartkontrollen.

## 6. Pixel-, spel- och ljudregressioner

BottomBorder-flytten skriver P0 direkt efter WSYNC. De 448 nya proven per ROM omfattar alla fyra kartor, låst/öppen dörr, båda spelarreflektionerna och y153..159 med den verkliga binära masken. Historiskt vittne (35,159)/(40,181) ingår. D1:s24 extra gula pixlar återkommer, D2 ger0 extra/0 saknade. Det är ett giltigt pixel-PASS i denna domän, inte ett generellt flimmer-PASS.

Den nya strikta same-Y-matrisen ger exakt samma raster-/state-streamhashar som utvecklarens D2-mätning: raster `189b7afcbf1f166a1f1ac19bb17ff2b8777f4f2d043e01e84b60de6f1b1639f7`, state `22735c79c89ab3b2c02806753a01bc2326e57d6e75a3cd7bfc39459ce35b7290`. Allt i matrisen är faktiskt Gopher-raster från injicerade scener. Delade vita pixlar tillskrivs inte automatiskt två individer. De2 160 breda utvecklarproven med delvis ogiltiga vägg-/nyckelplaceringar förblir arkiverad diagnostik, inte nya produktfel.

34 nya händelseprov återkör K1:s fördröjda pickup, fatal arrival med olika poäng/liv, samtidiga skott/död/exit, dörrpassage, överlevarbonus och BEST. De konstgjorda nederkants-NPC-y160-fallen är uttryckligen boundary-injektion, inte naturliga rutter. 32 nya diagonalprov visar att en blockerad axel inte stoppar den fria. CPU-domänen täcker progression till tier11, död utan tierökning, poängtak och en-gångs-extraliv. Ingen ny nionde blind naturlig exit eller obegränsad nåbarhetsgaranti hävdas.

Oförändrad musikbank och registerdesign minskar regressionsytan, men är inte ensam ett ljudbevis. Den nya 65-stegskörningen testar kill som avbryter pickup, sista kill/calm, extralivscuens prioritet, reset, game-over-svans och restart. Den mäter faktisk spel-/effektstatus utan ny PCM-observer. Ingen subjektiv lyssnings-PASS påstås.

Separat **arkiverad evidens, omräknad offline**: utvecklarens3 691 rasterframes har alla framehashar omkontrollerade. 3 529 stabila aktiva frames ger0 extra vita/gula/guldpixlar,0 saknade spelarpixlar,692/692 skott,183 synliga nyckelframes varav177 kompletta och6 med verklig vit/gul överlapp. Utvecklarens D1/D2-jämförelse har3 691 lika public states och raster, lika ljudregisterrader och identisk baskanal. Melodins råa kanal skiljer150 384 av1 933 641 samples inklusive boot, förenligt med flyttad subframe-tid för registerskrivningar. Detta är arkiverade PCM-resultat, inte nyinspelat eller globalt sampleidentiskt ljud.

## 7. Arkiverad CI kontrollerad proportionerligt

Actions47059961809 har22/22 lyckade jobb;47060997290 har5/5. Deras gröna status ersätter inte det nya riktade underflow-vittnet. MAIN:s redan hash-/CRC-granskade fulla250 000-stegsarkiv återupprepas inte bara för räknarens skull.

Som råloggskontroll laddades extended777-artifact15696704608 ned direkt på nytt: ZIP-SHA `b6d346a1fd931f722c506959e0fa7127414b991dd88e51f3e8ec9d31301c4b01`, CRC PASS, byggd ROM har exakt D2-hash. Raw identity säger intended20000, sammanfattningen har felaktigt intended10000 men completed20000, hist262=19977, bad[]. Metadatafelet bevaras; ingen felaktig intended-siffra används som bevis för körlängd.

De tre officiella Drive-paketen source/native/AV laddades ned, SHA- och ZIP-CRC-kontrollerades. Deras SHA är `3402a7271ecf76fa96169c23a79d43b7fd2653b691b1a8c4ab8cbf3fd6762ee6`, `7a62ab632a92b8e7b4da39150fdc5ad0a88e0b8156161551f1a472a43fa0d6a1`, `ee2939242746d164ba715ce0fd043a59e8e847eedd244cb8a0ba3e7c6aaab337`. De nya resultaten hålls åtskilda från dessa utvecklararkiv.

Ny oberoende Stella-CI: https://github.com/Odourman/let-me-out/actions/runs/47067589339 . Dess ZIP `d16900b44267948e11000d21880fa14a5727353eec1ef3dcf5d562dfd0465426` är återläst och CRC-/ROM-kontrollerat. Bilderna har faktiskt inspekterats. Det är en begränsad smoke-körning, inte ett andra bevis för den injicerade VBLANK-fixturen eller universell hårdvarutiming.

## 8. Konkret nästa flimmeralgoritm: förberäknat val, separerad beräkningsfas

Gamla HEALTH E3 `fe332b2143d79fef2f9ff344359e0b870b9c4d21` räknar levande NPC i loop, dividerar FrameClock med3 via upprepade subtraktioner, tar modulo live-count med ytterligare loop och söker vald individ i en tredje loop. Bankövergångar kommer ovanpå. Det gav tidigare289 vid seed777/steg3767; den gamla E3-ROM:en är fortfarande underkänd. Den har inte integrerats eller byggts om här.

### A. Exakt E3-val i 640 byte

`live_mask = sum(1<<i for i in 0..4 if Life[i]&128)`.

Offline byggs `Pick[20][32]`. För mask!=0 är posten den stigande individlistans element `(phase % popcount(mask))`, phase=`floor(FrameClock/3)`. För mask0 används gammal defaultprioritet `FrameClock%5`. KeyState!=1 behåller gammalt beteende. Alla32 masker, inklusive det defensiva mask31-fallet, finns med; normal golvnyckel innebär högst fyra levande eftersom bäraren är död.

60+1 rader av low/high-adresser mappar FrameClock direkt till en 32-byte-rad. Post60 aliaserar fas0, eftersom HUD redan har ökat klockan innan videon normaliserar60 till0. Inga runtime divisioner/moduloloopar behövs. Radens low är0,32,...224 och maskY<=31; ingen `(ptr),Y`-pagecross. RowLow/RowHigh/defaulttabellerna placeras så även deras absoluta X-läsningar undviker pagecross.

`table_feasibility.py` verifierar samtliga1 920 mask/clock-par för E3-ekvivalens, plus lika många för alternativet nedan. Det är en Python-modell, inte en ny ROM eller TIA-PASS.

### B. Bättre periodskarv vid tre överlevare, samma tabellstorlek

E3:s20 tripletter delas jämnt av1,2,4,5 men inte3. Vid tre levande kan dess rena modulo få ett15-frame-intervall över60-frame-skarven. I den alternativa offline-tabellen används rankföljden:

`0,1,2,0,1,2,0,0,1,2,0,1,2,1,0,1,2,0,1,2`.

Varje individ får återkommande chans med högst fyra mörka-nyckelintervall emellan. I den idealiserade same-Y-modellen, där endast mörka nyckelframes kan ge NPC-reservationen synlighet, blir största periodiska frånvaron för1/2/3/4 levande **2/5/11/11** frames. E3-ekvivalent tabell ger2/5/14/11. Alla fyra originalmasker och logiska koordinater förblir oförändrade. Detta är en schemamodell med antagen lyckad reservation, **inte** en garanti för faktiska synliga pixelmasker i godtycklig scen. Geometri, P0-assist och andra konflikter måste fortfarande rastertestas. Fem levande ger14 i modellen och hanteras defensivt; det är inte det normala golvnyckelfallet.

### C. Rekommenderad fördelning av arbete

Att göra allt direkt i VBLANK beräknas kosta upp till96 cykler inklusive bankvägar och default-/savearbete, ungefär84 mer än den gamla12-cyklers initialprioriteten. Det ryms inte konservativt i den observerade59-cyklersmarginalen och framför allt inte i den nya redan överskridna baselinevägen.

Förbered i stället **hela nästa prioritet** efter sista tillståndsändringen i overscan. Spara individindex i `$f5`, vars nuvarande PlanOrigin-livstid har slutat efter planering/rendering. Nästa Plan läser cachen innan den senare skriver PlanOrigin på samma adress. Cachevärdet används bara om KeyState fortfarande är1. Vid reset/nytt rum/ingen golvnyckel används ursprunglig prioritet, så en gammal cache behöver inte vara giltig där.

```text
efter FinishEvents och alla init/reset/room-done-vägar, före videoåtergång:
    om KeyState != 1: gå till oförändrad återgång
    mask = de fem Life-MSB:na
    phase = FrameClock, med adresspost60 = post0
    cache_f5 = Pick[row_address[phase] + mask] om mask != 0
               annars Default[phase]

i Plan, efter befintlig KeyState==1-kontroll, före blink/reservation:
    Priority = cache_f5
    PlanMin = cache_f5  // temporär kopia tills eventuell nyckelreservation avslutas
    behåll oförändrad nyckelcadence

i PlanRefine efter nyckelreservation:
    Priority = den sparade PlanMin
    fortsätt befintlig ReservePriority/Sort
```

Placera cacheberäkningen på **alla** relevanta återgångar efter DeathTicks/Touch/FinishEvents och eventuell InitRoom/FinalNextRoom. Den får inte använda tillståndet före sista döden/nyckeln, och får inte skjutas upp till efter det att nästa Plan redan behöver det. X måste återställas där det är ett verkligt kontrakt; befintlig SkipUpdate laddar RoomNumber igen. Stack, musikfas och F6-returadresser får inte ändras av en ny JSR-kedja.

### D. Cykel-, ROM- och RAM-budget

Följande är en instruktionskalkyl för en möjlig banktrampolin med samma-page branches och page-aligned tabeller. Den är inte uppmätt kandidat-ROM-kod:

| Overscan, golvnyckelväg | Värsta cykler |
|---|---:|
| LDA KeyState/CMP/BNE ej tagen | 7 |
| STA F6-hotspot + JMP hjälprutin | 7 |
| LDA0 + fem unrollade BIT/BPL/ORA + TAY | 39 |
| BEQ mask0 ej tagen | 2 |
| LDX FrameClock, två adressläsningar/stores, LDA(ptr),Y | 22 |
| STA cache_f5 | 3 |
| JMP returtrampolin + STA hotspot + JMP fortsättning | 10 |
| **Summa, defensivt fem levande** | **90** |

Vid högst fyra levande är denna väg högst89, eftersom en död slots BIT/BPL-väg är en cykel kortare. Utan golvnyckel kostar gate8 cykler om branch håller sig på sidan. Mask0 har egen kortare defaultväg, utan division. Om framtida placering orsakar pagecross måste kalkylen höjas, inte avrundas nedåt.

VBLANK får ett9-cyklers cacheload/store/save efter befintlig key-gate; på tänd nyckelframe ersätter PlanRefine6 cykler av det tidigare12-cyklers omvalet, netto ungefär+3 där och+9 på mörk nyckelframe. Detta är en liten men fortfarande verklig belastning och ger ingen dispens för den nya baseline-underflowen.

Observerad naturlig overscan-reserv i KeyState1-domänen är317 cykler till noll: en89/90-cyklers beräkning ser därför betydligt rimligare ut där än i VBLANK. Utan nyckel skulle8-cyklersgate lämna85 av den observerade93-reserven. **Detta är hypotesprövning mot uppmätta domäner, inte säker WCET eller godkänd tilläggsbudget.** Den felande baselinevägen måste repareras och både faserna mätas om på den faktiska implementeringen.

Native listinginventering: bank0/1/2/3 har225/2153/71/225 faktiska ORG-gapbyte. Maskernas2 110 utfyllnadsbyte per videobank är adress-/Y-skydd och räknas inte som ledigt. Bank1:s största gap är515 byte, så640-tabellen får inte läggas där som ett enda block.

| Föreslagen bank1-reservation | Byte |
|---|---:|
| Pick-rader0..7, f500..f5ff | 256 |
| Pick-rader8..19, fd00..fe7f | 384 |
| RowLow61, f100..f13c | 61 |
| RowHigh61, f140..f17c | 61 |
| Default61, f180..f1bc | 61 |
| Hjälprutinkapacitet f200..f25a | 91 |
| Returtrampolin f6aa..f6ac | 3 |
| **Reserverat i riktiga bank1-gap** | **917** |

917 är kapacitetsreservation, inte färdig kodstorlek. Varje intervall har maskinellt kontrollerats mot D2:s native ORG-gap. Bank2 behöver dessutom en liten dispatch/gate och ändring av befintligt prioritet/refine-ställe; dess71 lediga byte är fragmenterade och exakt branchlayout måste verifieras i nästa avgränsade arbete.

Ingen ny allokerad RIOT-byte eller större stack behövs i förslaget. Nytt livstidskontrakt: en byte `$f5` lever från slutet av föregående logic-uppdatering till nästa prioritetval. Två pointer-scratch `$ec/$ed` används efter att föregående raster/plan är klar; `$ee` sparar prioritet innan SortNext initierar PlanMin. Alla är befintliga alias. Boot, meny, rumbyte, död och avbruten plan kräver särskilda init-/livstidsprov. Det är inte ett påstående om att det finns tre obetingat fria RAM-byte.

## 9. Alternativ och nästa avgränsade implementation

**Rekommendation till MAIN:** behåll D2 fryst, mottag de två specifika reparationerna med deras domänbevis, men ge inte generellt HEALTH-/produktgodkännande. Beställ först en avgränsad VBLANK-reparation mot scenen i avsnitt5, med D1/D2-negativkontroller och exakt262 som mål. Ny flimmerimplementation ska inte startas automatiskt av denna rapport.

Prioritera ett mätbart färre antal instruktioner i den befintliga plan-/positioneringskedjan. Den felande scenens36 SortScan-iterationer och fem PlanPosition-poster är konkreta mål. En sammanhållen160-byte-positionstabell skulle kunna ersätta Low/High-dispatchens cirka17 cykler med LDX zp,Y + LDA abs,X,8 cykler, alltså omkring9 per valt objekt/45 vid fem. D2:s nuvarande80+80-tabeller ligger separat vidf8b0/ff26; det finns inte ett visat ledigt160-byte-block i bank2. Detta kräver säker dataompackning och adressbevis och är **ensamt sannolikt otillräckligt** mot det aktuella underflow-vittnet. Det får inte beskrivas som en redan genomförd fix.

Även eliminering av upprepade scans eller tidigare förberedelse av färdiga renderingsdata kan prövas. Sådana förändringar måste bevara exakt tie-break, reservationsordning, key/P0-assist och kart-/maskdata. En timerändring eller flytt av synliga rader får inte användas som ett tyst nytt bildformat. En underflowtålig vänteloop är bara en fail-safe om den fortfarande missar den fysiska bilddeadlinen.

Efter reparerad baseline är den separerade cache-/640-byte-tabellösningen den konkreta förstahandskandidaten för ett nytt, separat auktoriserat flimmerprov. Börja med E3-ekvivalent tabell för tydlig jämförelse; pröva sedan den förbättrade treöverlevarskarven som separat modellvariant. Kräv:

1. Två reproducerbara byggen, rätt F6/16KiB och bevarad D2-fallback.
2. Nya negativa och positiva tester av både777-vittnena, seed911/steg2121 och den nya fyr-NPC/nyckel/skott-fixturen. Alla ordinarie frames262, ingen underflow vid avsedda väntestarter.
3. Uppmätt minsta VBLANK/overscan-reserv var för sig på faktiskt byggd kod, inklusive fulla branch-/bank-/pagekostnader och ingen antagen extra132-cyklersbudget i VBLANK.
4. Strikt same-Y, dödsanimation, nyckelpickup, dynamiska masker, verkliga O1-exklusiva pixlar och maxfrånvaro per individ; ingen förbättring enbart i totalsumman.
5. K1/E1, RNG/form/bärare, fem live/dead, score/BEST/lives, fyra dörrar/kartor, stack/RAM-livstider och faktiska ljudhändelser.
6. Separat slutlig VERIFICATION och användar-/hårdvarubedömning. Ingen merge, release, mapper-/PAL-ändring eller G5-stängning följer av detta.

Återbruk av de30 tricksen är konkret: #04 rättvis reservationscadence, #21 uppmätta fasbudgetar, #22 livstidsalias och #24 förberäkning/bankplacering kombineras här. #01/#02/#09/#10/#14/#15 för verklig samtidig återanvändning är alternativ först när ett exakt kompatibelt X-/Y-/färgfall och dess76-cyklersschema kan visas. NUSIZ-kopior eller VDEL ger inte i sig en ny fri-X-generator; M1/BL delar redan färger med vita NPC respektive brun PF, och M0 är gult skott. Ingen historisk negativ Venetian-/maskvariant återinförs som generell lösning.

## 10. Reproduktion och begränsningar

Bygg D2 från exakt sourcecommit med native DASM:

```sh
python3 rom/fullgame/build_finish.py --polish --new-gait --aggression 5 --fast-box --animation-polish --curve-audio --music-v4 --fair-key --dual-priority --fast-touch --event-priority --out /ABS/PATH/build
```

Testverktygen under health-d2/tools pekar på checkoutens rom/fullgame-moduler. Stock Gopher söks via den dokumenterade BIN-sökvägen i capture.py; anpassa symlänk/sökväg till exakt v0.57.2. py65-verktygen använder `/tmp/health-py65` med1.2.0. Testresultat sparar det faktiska ROM-hashet. De första misslyckade lokala starterna med relativ ROM-sökväg finns kvar som launch-negative-loggar och räknas inte som ROM-fel. CPU-instruktionsmodellen certifierar inte TIA, timer eller ljud.

Primärkällor för extern research: Steve Wrights ursprungliga [Stella Programmer's Guide](https://www.atariage.com/2600/programming/2600_101/docs/stella.html), särskilt timer/WSYNC/player/resurskontrakt; använd Gophers taggade [RIOT-timerkälla](https://github.com/JetSetIlly/Gopher2600/blob/v0.57.2/hardware/riot/timer/timer.go), också sparad i paketet, för exakt emulatoravläsning. Cykelkostnader för D1/D2 är räknade på verkliga ROM-instruktioner i py65, kandidatkostnader är uttryckligen instruktionskalkyl. Ingen extern AI-sammanfattning eller söksnippet används som hårdvarubevis.

Kvarstående gränser: naturlig nåbarhet för det nya injicerade underflow-vittnet, global WCET/stackgräns, universell raster-/flimmerfrihet, ny sampleidentisk ljudgaranti och fysisk konsol/TIA-revision är inte verifierade. Rapporten ger ett faktiskt negativt baselineprov och en konkret nästa algoritm; den ger inget implementerings- eller produktgodkännande.
