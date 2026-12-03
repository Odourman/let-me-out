# LET ME OUT! - HEALTH D3 och AI 2.0-beredskap till MAIN XIII

2026-12-03. Order [7376201390](https://github.com/Odourman/let-me-out/issues/31#issuecomment-7376201390), framtida användarmandat [7374836168](https://github.com/Odourman/let-me-out/issues/31#issuecomment-7374836168), senare rådgivande tillägg [7376875976](https://github.com/Odourman/let-me-out/issues/31#issuecomment-7376875976).

**FOCUSED_HEALTH_PASS_IN_TESTED_DOMAINS · READY_FOR_MAIN_TO_COMMISSION_BOUNDED_TRIAL · NO_PROMOTION**

D3 reparerar det tidigare riktade VBLANK-felet och behåller den granskade renderingspolicyn. Inget nytt bekräftat ROM-fel har hittats. Det finns nu konkret utrymme för ett kompakt rättvist prioritetsval i bank 1. Overscan är fortfarande den snäva fasen för ny jaktlogik. Kombinationen AI/schemaläggare/horizontal multiplexering är ännu inte implementerad eller verifierad.

Final D3 är oförändrad. Endast testverktyg, offlineanalys, rapport och separat CI har skapats. Ingen ny AI-/renderer-ROM, borttagen produktionskod, merge eller release. **G5_FORMAL_OPEN; INDEPENDENT_VERIFICATION=NOT_RUN**. HEALTH-resultatet ersätter inte separat slutverifiering eller konsolprovning.

## Frysta objekt och reproduktion

| Objekt | Identitet |
|---|---|
| D3 byggd källa | `6469c02c604d77ff09b0239d576f8290ab097b97` |
| D3 arkiv | `662e289817db10dc75b922118b0018ce908d79be` |
| D3 ROM SHA-256 | `3b537293cebb76bd9e1b0eb5abe578a5455e20673a978852786e4425d7e1ef32` |
| D3 Git-blob | `70b63ef99f8c26640da0785cac6e02e6732a546e` |
| D2 referenskälla | `c0dd2241a5589a8d79cd016963fa309b7666c96f` |
| D2 ROM SHA-256 | `55ca3e615b7f21237c038da0dda990fe4b371c091e516d05bea957adb57c67e7` |
| Format | NTSC, standard-F6, 16 384 byte, ingen extra kassett-RAM |

Aktuell arbetskö, AGENTS, fullständiga order/migration/leverans, tidigare D2 HEALTH och tidigare AI-rapport har lästs. Den nya köposten om kombinerad vertikal/horisontell multiplexering har införlivats som rådgivande scope; den startar ingen implementation här. Historiska tester och de 30 tricksen återanvänds utan ny allmän undersökning.

Två nya native DASM-byggen av D3 matchar exakt beställd hash. Samma källträd utan `--d3-planner` bygger exakt D2-negativet. Direkt bankdiff D2/D3 är **1/1119/0/1 byte**. De två videobankernas enda ändring är val av plannerbank; bank 2:s spel-/händelselogik är byteidentisk. Timervärden och RAM-adresser ändras inte.

Bygg från repository root:

```sh
python3 rom/fullgame/build_finish.py --polish --new-gait --aggression 5 --fast-box --animation-polish --curve-audio --music-v4 --fair-key --dual-priority --fast-touch --event-priority --d3-planner --out /ABS/build
```

Native DASM från upstream, py65 1.2.0 samt stock Gopher2600 v0.57.2 användes. Gopher-binärens SHA är `801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da`. Versions-/byggloggar och ROM-listingar ingår. Tidigare lokala resultat som försvann vid miljöunderhåll räknas inte som evidens; nedanstående nya resultat kördes efter återställningen.

## Nya oberoende resultat

| Kontroll | Nytt resultat |
|---|---|
| Ursprungligt injicerat vittne | D2:289, D3:262 |
| Samma utan fasbrytpunkter | D2:262,289; D3:262,262 |
| Kontrollvarianter | D3 calm/tier0/utan skott/utan nyckel/flyttat skott:262 |
| Ursprunglig tät matris | 384 fall, 768 timerpunkter, alla262, ingen expiry |
| Ny matris med fem levande + skott | 128 fall, 256 timerpunkter, alla262, ingen expiry |
| Faktiska CPU-instruktioner, utvecklarens differential återkörd | 12 001 exakta utfall |
| Ny adversarial CPU-differential | 10 240 exakta utfall; båda initiala stackpariteterna FC/FD, köstorlek0..5 |
| K1/E1, död/pickup/exit/BEST | 34 riktade native fall PASS; största observerade stackdjup7 |
| Nederkant | 448 nya native fall, extra/saknade spelarpixlar0/0 |
| Strikt same-Y | 840/840 med262; noll extra vit/gul/guld och saknad player/shot/PF |
| Flimmer i samma matris | Oförändrat344/2040 kompletta levande masker, maxfrånvaro[14,14,14,8,4] |
| Ljudhändelser | 65 steg, boot40 +64x262; effektprioritet, sista kill/calm, reset, game-over och restart PASS |
| Naturlig budgetkampanj | 30 870 controllerstyrda steg, 6 579 fasprover, 3 328 samplade frameutfall utan avvikelse |

CPU-differentialen jämför faktiskt byggda 6502-instruktioner, relevanta köbytes inklusive sentinel/fine/delay, P0-ägande/pointer/färg, skyddad spel-/ljud-RAM, F6-retur och SP. Den nya kohorten täcker lika Y/ties, utspridda band, topp/botten, frame0/1/2/58/59, samtliga live-masker, levande/döende/borttagna objekt, nyckel/skott och alla fyra rum. Den är injicerad domänkontroll, inte naturlig nåbarhet eller TIA-bevis.

Vittnets planneranrop inklusive bankcall/retur tar **2398→1977 cykler**, besparing421. Den nya adversarialkohorten sparar69..413 cykler beroende på köinnehåll. Siffrorna har olika domäner; 421 är inte en universell besparing. D2:s tidigare2374 avsåg en snävare plannergräns och blandas inte med call/retur-mätningen.

I native vittnet flyttas WaitBlank från **SL41 CL79, INTIM=e1, TIMINT=true** till **SL35 CL79, INTIM06/remn2a, TIMINT=false**. Scenen med fyra utspridda NPC, golvnyckel och aktivt skott bevaras. D3 får362 cykler till första noll,426 till underflow. Naturlig nåbarhet för scenen är fortfarande inte visad.

## Timing, bankhantering och RAM

Den faktiska F6-kedjan är video-bank0/3 `FinalPlanCall` vidFFA1 → bank1, JMP D3Plan. Returen läser RoomNumber, väljer bank0 för A/B eller bank3 för C/D och når rätt RTS vidFFB0/FFB4. Det gamla planneranropet till bank2 används inte av D3. Reset/InitGame, meny, HUD och musik behåller sina separata bankvägar. Differentialen kontrollerar faktiskt bankbyte `[plannerbank, ursprunglig videobank]`; ett godkänt CPU-utfall är inte ensamt en pixelkontroll.

D3 behåller strikt minimum vid fallande slotindex5..0, alltså samma tie-break som D2. FF-sentinel hoppas över innan lägsta tillåtna band jämförs. Prioritet, nyckelreservation, andra reservationen, dödsgräns12/13 och P0-assist är ekvivalenta i de körda domänerna. D3SetupTable är page-aligned och D3PositionTable innehåller160 exakta X-värden på en sida. Giltiga aktuella NPC-/spelpositioner och assistens X ligger inom tabellen; det är ingen ny frihet att indexera160..255. Framtida horisontella försök måste bevara detta intervallkontrakt.

| Fas / ny mätning | Prover | Minst cykler till noll / underflow |
|---|---:|---:|
| Naturlig VBLANK | 3251 | **515 /579**, seed911 steg2121 |
| Naturlig overscan | 3328 | **93 /157**, seed777 steg9336 |
| Naturlig golvnyckel, VBLANK | 87 | 515 /579 |
| Naturlig golvnyckel, overscan | 87 | 317 /381 |
| Tät384-matris | 384 per fas | VBLANK362 /426; overscan611 /675 |
| Ny fem-live128-matris | 128 per fas | VBLANK666 /730; overscan758 /822 |

Seeds/längder:777/10000,911/4000,101/5700,1223/8170,55731/3000. Täta fönster omfattar777/3767 och9336,911/2121 och3882,101/5652 och1223/8127. Var tionde ordinarie frame och extra historiska fönster samplas. Detta är inte kontroll av varje mellanliggande frame eller global WCET. Gamla313/3892,17 och2026 täcks av det proportionerligt återlästa arkivets stress; de har inte alla körts om lokalt enbart för totalsiffror.

För ej expired TIM64T med INTIM=I>0 och dividerrestR används `(I-1)*64+R` till första noll, `I*64+R` till underflow. Expired-värden räknas aldrig som positiv reserv. Alla avsedda nya väntestarter är oexpired. Boot och synlig HUD före ny timerstart hålls åtskilda. Nollmarginal är inte automatiskt säker extra kodtid: läsfas, vänteloop och sista WSYNC ska fortfarande passa. **D3:s VBLANK-vinst ökar inte overscanreserven.**

Scratch återanvänds i samma ordning: EC=PlanCount, ED=PlanEnd/AssistId, EE=PlanMin/AssistShape; EF..F4 kandidater blir delaykö; E5 är ChosenMask under urvalet men FineQueue därefter; F5 är PlanOrigin under planering. D9..DB blir MapPtr/MapSavedY i speluppdateringen. F6/F7 är musik-/effekttillstånd, inte lediga bridgebyte. Kösvansar innehåller BEST och QueueX0..6 skrivs också av HUD. PrepareEvent läser sentinelns QueueColor före sin grenkontroll. Därför är generella "lediga köbyte" eller ChosenMask efter Plan inte säkra cacheplatser. Nya stack- eller RAM-livstider behöver eget bevis; nuvarande observerade7 är ingen global128-byte-garanti.

## Faktiskt ROM-utrymme och återvinningskandidater

Native listinginventering ger ORG-gap **225/1021/71/225 byte**, största sammanhängande **144/151/19/144**. Spriteutfyllnad och F6-hotspots räknas inte som fria. Den gamla917-byte-layouten krockar med D3:s planerare och används inte.

En ny konservativ instruktionsgraf utgår från reset i alla fyra banker, båda branchvägar och JSR-returfortsättningar. Varje indirekt JMP överapproximeras med alla emitterade instruktionsstarter i samma bank. Grafen besöker3865 instruktioner, har inga oklassificerade destinationer och inga indirekta JMP i bank2. Den visar följande gamla bank2-områden utan nådd kod:

| Kandidat, bank2 | Byte |
|---|---:|
| F690..F8FF: gammal Plan, SetupTable och PositionLow | 624 |
| FD00..FE4F: gammal AssistPlan och plannerdata | 336 |
| FA71..FA89: gammal PlanRefine | 25 |
| FF26..FF75: gammal PositionHigh | 80 |
| **Summa** | **1065** |

Det räckte inte att söka symbolnamn. Aktiv `FinalModHi-128,X` har basFDED, som ser ut att läsa gammal PriorityTable. Den vägen nås dock endast med X128..255 och läser därför **FE6D..FEEC**, som ska bevaras. FinalModLow har X0..127; CurveOffsets X0..3; cardinalY index0..15; ColumnMask/BoxMask index0..31; spawnindex0..6; RoomNumber0..3. MapPtr läser kollisionssidor F9..FC, offset0..109; FA71 ligger efter den110-byte-kartan. Dessa effektiva intervall är kontrollerade mot återvinningsområdena i `reachability.json`.

Detta är ett käll-/listing-/kontrollflödesbevis under dokumenterade giltiga tillstånd och okorrumperad stack, inte en utförd borttagning. Nästa implementation kan separat villkora bort de gamla inkluderna och deras oanvända entry-stubbar utan att flytta levande kollisions-/modulo-/ljuddata. Rebuild, samma bankreturer och relevanta beteenden måste verifieras efter trimningen. Möjligt bank2-gap blir1136 byte, med F684..F8FF som ett636-byte-block när befintligt12-byte-gap ansluts. Frysta D2/D3 förblir negativa/positiva referenser.

## Kompakt rättvis prioritering direkt i VBLANK

**Förstahandsrekommendation:** gör det framtida fair-valet direkt i bank1, utan D2-förslagets overscancache eller ny cross-frame-livstid. D3 har plats och uppmätt VBLANK-marginal för ett begränsat verkligt försök. Det tidigare variabla HEALTH E3:s divisions-/moduloloopar återinförs inte.

Faktorisera den tidigare640-byte-tabellen:

```text
mask = de fem Life-MSB:na
om KeyState !=1 eller mask==0: använd oförändrad default
base = CountBase[mask]                 // (popcount(mask)-1)*20
rank = Rank[base + Third[FrameClock]]  // Third=clock/3, Rank=phase%count
vald = Select[rank][mask]              // rank:te levande individ i stigande index
spara vald före nyckelreservation; använd samma vald i refine
```

Alla1920 mask/clock-kombinationer har verifierats offline mot exakt gamla E3-valet, inklusive defensivt mask31 och defaultmask0. Det är en algoritmmodell, inte en byggd renderer eller ny flimmer-PASS. Den tidigare identifierade treöverlevarskarven kan senare prövas genom annan Rank-rad, separat från ekvivalensvarianten.

| Ny bank1-allokering | Adress | Byte |
|---|---|---:|
| CountBase | F0D9 | 32 |
| Third | FBBA | 60 |
| Rank, fem20-rader | FC96 | 100 |
| Select, rank0..3 | F680 | 128 |
| Select, rank4 | F900 | 32 |
| Fem low/high-radadresser | FA88 | 10 |
| Hjälprutinkapacitet | F400 | 96 |
| **Summa reservation** | | **458** |

Varje intervall passar maskinellt kontrollerade D3-gap. Lookup-data kostar362 byte; uppskattad hjälpkod94 ryms i96-byte-reservationen. CountBase+31, Third+59 och Rank+99 håller sig inom respektive sida. Select-raderna är32-aligned och `(ptr),Y` med mask<=31 korsar inte sida. F400-hjälpen kan hålla sina lokala branches på F4-sidan. Detta måste bekräftas i faktisk assembler, inte antas efter en senare kodändring.

Övre instruktionskalkyl: JSR6 +key-gate7 +unrollad BIT/BPL/ORA-mask37 +spara/TAX5 +count/rank/radlookup/stores/X-återställning/RTS69 = **124 cykler** för helper-call, cirka112 mer än den gamla12-cyklers initialprioriteten. Vanlig defaultväg cirka35 totalt. Ingen F6-växling behövs. Ett nytt tillfälligt JSR ökar stackanvändningen där med2, men är inte samtidigt nästlat med den senare assistens JSR; verifiera det i byggd kod.

EE håller först mask, sedan vald prioritet; ED håller count-base, sedan pointer-high; EC håller pointer-low. Dessa livstider är före ordinarie Count/End/Min-init. Refine måste läsa den sparade EE-prioriteten innan SortNext nollställer dess livstid. Inga nya RIOT-byte behövs i förslaget. Med baselines min362 lämnar en112-cyklers ökning ungefär250 till noll i den uppmätta domänen. **Detta är en rimlig försöksbudget, inte ett WCET-bevis eller garantiförbättring av flimmer.**

## Gruppmedveten AI: konkret budget och säker cache

Använd faktiska intervall `[D3SetupTable[Y],Y+9)` och för nyckel `+7`, med exakt likhetssemantik vid gränser. En fast regel som "olika Y" eller "nio rader räcker" beskriver inte D3:s setupkostnad. Exakt NPC/NPC- och NPC/nyckel-overlap har dessutom faktoriserats till **32 byte per partyp**: åtta Y-mod8-faser gånger32 relativa Y-bitar. Båda modellerna har var för sig kontrollerats för alla **23104** par med Y8..159 mot den verkliga formeln. Detta sparar data, inte automatiskt CPU; bitutpackning/indexering kan kosta mer än två direkta intervalljämförelser. Top-exit-/player-Y utanför domänen omfattas inte av modellen.

En direkt all-peer-beräkning för två kandidater innebär upp till åtta intervaltester, plus live/death-filter, pursuit-/legalityvillkor och indexering. En försiktig första uppskattning är **300..400 VBLANK-cykler**, inte en verifierad kostnad för kod som ännu inte finns. Den får inte läggas ovillkorligt i overscan med93 cyklers observerad slutmarginal. Inte heller får full AI-prep och fair-helper summeras mot362 och kallas säkert.

Praktisk första AI-only-variant:

1. Förbered endast nästa schemalagda individ, Quota, och högst två relevanta förflyttningsalternativ. Prioritera riktningar som både behåller verkligt jaktframsteg; omedelbar dödlig kontakt och baslinjens fallback går före lägre renderkonflikt. Inga extra väntesteg eller hårda band.
2. Lägg valfri geometri-prep **efter färdig plan/positionering/PrepareEvent men före WaitBlank**. Vid hög köbeläggning utan konflikt behövs ofta ingen AI-hjälp. Vid få ritade men många kvarvarande individer finns ofta mer VBLANK-tid.
3. Använd en uttrycklig timer-gate och invalid-cache-fallback. Exempel för en framtida bevisad400-cyklers prep: INTIM>=9 vid en oexpired TIM64T ger minst513 cykler till noll; reservera även dispatchkostnad och minst76 som praktisk guard. Om byggd kostnad blir högre höjs gate eller arbetet minskas. Detta är ett provupplägg, inte en ändrad timer eller dold deadline-waiver.
4. Packa endast jämförelseresultat, förväntad vertikal riktning, Quota-token och valid i en byte på **F5 efter PlanOrigin:s sista användning**. F5 har ingen aktiv användning i videokedjan/HUD/spellogiken före nästa planerare; den får inte skrivas mitt i D3Sort. Töm valid före varje misslyckad prep och vid init/reset/meny-/rumvägar.
5. Cache ska beskriva NPC-geometri, inte anta att spelarposition, nyckel eller levandestatus är oförändrade efter Gameplay. NPC-koordinater ändras först i den schemalagda uppdateringen. Befintlig Life1 kan försvinna vid DeathTicks och ska invalidera eller utesluta prepen. Nytt skottdödat objekt har däremot kvar sitt9-raders dödsband. Nyckeln kan falla/plockas och ska hanteras färskt eller uteslutas ur den cachade delkostnaden.
6. Förutsäg stride med **nästa logikfas FrameClock+1, inklusive60**, eftersom HUD inkrementerar före logik; videons senare clamp till0 får inte tillämpas för tidigt. Validera Quota, riktning, aktuell legalitet och aktuellt jaktframsteg före konsumtion. Vid mismatch: vanlig chase. Framåtriktningar som byter sida när spelaren rör sig får inte använda en gammal vertikalpreferens.

Sikta initialt på **20..40 extra overscancykler** för konsumtion/gate, inte en full gruppscan där. Den observerade93-reserven gör även detta till en budget som måste mätas på den nya retry-/contactvägen. Extra legalitetsprov eller fler retries tillhör kostnaden och får inte räknas bort. Exakt implementation och säker stale-state-hantering är nästa utvecklares uppgift inom MAIN:s kommande order.

## Horisontell tillämpbarhet och nästa försöksdesign

Det senare användarbeslutet omfattar villkorad horisontell multiplexering. Den nya offlinegranskningen använder faktiska RAM-tillstånd vid3251 samplade WaitBlank-entrys, varav3244 aktiva, från de fem nya controllerkörningarna. Den mäter nödvändig geometri, inte färdiga renderingsmöjligheter:

| Geometriskt villkor | Observerat |
|---|---:|
| Levande individpar | 30444 |
| Par med överlappande faktiska setup/end-band | 4875 |
| Sådana par med exakt X-differens16/32/64 | 136, fördelade på134 frames |
| Exakt samma Y | 282 par |
| Samma Y och X-differens16/32/64 | 8 par i8 frames, alla med differens16 |

Det är cirka4,1% av aktiva prover med minst ett potentiellt kompatibelt bandpar och0,25% med strikt same-Y-par. Sampling, spelstil och begränsat corpus gör detta till en tillämpbarhetsindikator, inte en universell frekvens eller omöjlighetsförklaring. Olika Y kan vara användbart, men då måste båda originalens nio rader och egna start/slut hanteras korrekt.

NUSIZ-copy bör därför börja som en smal renderer-only-variant för verkliga exakta par, inte genom ett nytt X-grid. Ytterligare maskfetch plus GRP1-store kostar minst ungefär8..9 CPU-cykler per aktiv maskrad innan branch-/write-window-/PF-/shotkostnader. RESP-retrigger och byte mellan NUSIZ-moder har ytterligare deadlines. En godkänd geometripost är inte ett76-cyklersschema. P0:s gula spelare och M0-skott delar färg-/kopieringskontrakt; att ändra NUSIZ0 kan även ändra skottet. P1/nyckel kräver sina verkliga färger. Ingen extra logisk individ eller mask får räknas fram ur delade vita pixlar.

Primärmaterial återöppnat för detta avgränsade tillägg: [Wrights Stella-guide](https://www.atariage.com/2600/programming/2600_101/docs/stella.html), [Davies spritegenomgång](https://www.randomterrain.com/atari-2600-memories-tutorial-andrew-davie-21.html), [Towers TIA-notes](https://www.retroisle.com/atari/vcs/Technical/Hardware/TIAnotes.php) och [Martins praktiska multiplexprov](https://bumbershootsoft.wordpress.com/2024/10/05/atari-2600-successfully-multiplexing-sprites/). Deras registermekanik och mätningar överförs inte som bevis för D3:s fria koordinater; inga främmande speldisassemblies har kopierats.

**Rekommenderad sammanhållen kampanj efter MAIN:s exakta startorder:**

| Variant | Första tekniska inriktning | Viktigaste falsifiering |
|---|---|---|
| Scheduler-only | Direkt faktoriserat val i bank1, cirka+112 VBLANK | Individuell starvation, key cadence, faktisk minsta marginal |
| AI-only | Villkorad VBLANK-prep för nästa individ, liten overscankonsumtion | Sämre jakt/contact, oscillation, stale cache, retry-deadline |
| Horizontal-only | Exakta uppmätta copy-/bandpar och oförändrade positioner | Nio maskrader, exakta pixlar/X/Y, PF/shot/nyckel och76c-writefönster |
| Combined | Endast komponenter som först visar egen vinst | Summerad CPU/RAM-livstid, hotens synlighet och faktisk jakt |

Behåll oförändrad D3 i varje gemensamt corpus. Jämför verkliga fulla/exklusiva pixelmasker per individ, max/p95/p99-frånvaro, samtidig synlighet och O1; jämför dessutom kontaktid, pursuitprogress, blockerade retries, korridor/hörn/camping. Använd både fasta indata och matchade adaptiva controllerpass; efter divergens är samma indata inte samma spelhistoria. Alla kartor/tiers, key/death/shot och gamla timing-/pixel-/cardinal-/K1/E1-vittnen ska ingå på den slutliga kombinationen. Ingen sammanvägd totalsiffra får dölja att en individ eller ett farligt hot blivit sämre.

## Arkivkontroll, leverans och begränsningar

Utvecklarens officiella evidens-ZIP återhämtades från rätt Drive-parent,78 845 023 byte, SHA `cf65b8ba89aba085878306aef48abb45e53d5370189797fc917a6e11b077135b`. Yttre CRC, samtliga39 inre ZIP-CRC och41 manifesthashar kontrollerades. Alla15 stressloggar lästes: korrekt D3-hash, completed10000 och9977 ordinarie262 per logg, sammanlagt149655, inga bad. De är **utvecklararkiv som kontrollerats**, inte nya150k HEALTH-körningar.

Arkiverad D2/D3 TIA-PCM, kanaler och register-CSV jämfördes på nytt och är byteidentiska i det matchade klippet. Ny65-stegs händelseljudkörning beskrivs ovan; ingen ny PCM-inspelning eller subjektiv lyssningscertifiering påstås. D1-cardinal/RNG/score/progression och väggdomäner körs inte om för antal: bank2 är exakt samma som redan oberoende granskade D2, medan händelse-, pixel- och plannerkorsningarna har testats på nytt.

Ny stock Stella-körning: [Actions47122665118](https://github.com/Odourman/let-me-out/actions/runs/47122665118), auditcommit `b2825949e9cba790da4733613da21b1e4893fd6a`. Native hashbyggning och joystick/skott/screenshot-smoke passerar. Det är ingen universell timing- eller hårdvarugaranti. De sju nya Stella-bilderna är faktiskt inspekterade: första visar titelskärmen, övriga visar spel, rörelse och skott. Stella-version6.7.1. Negativa utvecklar-CI för saknade beroenden och felaktigt förväntat856/860 bevaras i originalarkivet.

Rapportens scripts och råa nya debuggertransaktioner, native listingar/ROM, sammanfattningar, intervall-/allokeringsmodeller och arkivkontroller levereras tillsammans. `fixture_variants.py` och `fixture_no_phase_breaks.py` återger samma gamla RAM-fixture; `new_dense128.py` är den separat seedade fem-live-kohorten; `edge_equivalence.py`, `reachability.py` med `refine_reachability.py`, `factorized_readiness.py` och `horizontal_applicability.py` är reproducerbara analyser. Root är en checkout av den exakta källan; Gopher-symlänk enligt capture.py och py65 vid `/tmp/health-py65` behövs. CPU-modeller är inte rasterbevis.

Kvarstår: global WCET/stackgräns, uttömmande naturlig nåbarhet, nytt flimmer-/jaktresultat, fysisk TIA-konsol och separat slutlig VERIFICATION. MAIN kan nu ge en konkret avgränsad implementation under befintligt användarmandat. Denna rapport startar den inte och ger inte produktgodkännande.

Historiska negativa AI E3/E4/E5 enligt rapport vid c00806557bf3f16d0579b04f01acce66a15d739f och HEALTH E3 vid fe332b2143d79fef2f9ff344359e0b870b9c4d21 är olika experimentfamiljer. Båda bevaras; ingen av deras tidigare timing-/pixel-/jaktbegränsningar omklassificeras av D3.
