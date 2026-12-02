# LET ME OUT! – FINAL D RENEWED HEALTH AUDIT

Datum: 2026-12-02. Mottagare: MAIN XIII.
**HEALTH_PASS_REPAIRED_SCOPE_WITH_LIMITS.**
De tidigare blockerande H1/H2-fynden är reparerade i självständiga omprov. Inga nya blockerande fel har påvisats i de granskade vägarna. Detta är inte produktgodkännande eller separat oberoende VERIFICATION. G5_FORMAL_OPEN kvarstår.

## Exakt granskningsobjekt och auktoritet

Källcommit: ee14c4f8ab990ed1c482752107bc20906b572ddc.
Fryst binärcheckpoint: 465c90687fc444e1b0c9c481a25d906c787fe9a0.
ROM: 16 384 byte, standard F6, NTSC.
SHA-256: dc5953da936719b98f941f01c24d02463a18d071d9c59ca1157dab3f09d36edd.

Arbetsorder: https://github.com/Odourman/let-me-out/issues/31#issuecomment-7357558007
Bindande reparation: https://github.com/Odourman/let-me-out/issues/31#issuecomment-7352444155
Godkänt K1/E1-tillägg: https://github.com/Odourman/let-me-out/blob/ee14c4f8ab990ed1c482752107bc20906b572ddc/docs/APPROVED_EDGE_CASE_DECISIONS_K1_E1_2026-11-15.md

AGENTS, aktuell auktoritetskö, överlämning och Final D:s faktiska källpatch lästes. Senare FIRE/BEST/menu-regler bevaras; äldre RESET-only återinförs inte. Render-Aware AI har inte granskats, ändrats eller startats.

Produktionskoden är oförändrad. Auditgrenen innehåller endast nya test-, rapport- och workflow-filer. Den lokala exekveringsmiljön misslyckades vid start. De nya bygg- och emulatorkörningarna utfördes därför självständigt på GitHub Actions, inte som en påstådd lokal körning.

## H1: dödlig kontakt före upptagningsbonus – PASS

Ursprunglig verklig joystickfixtur: rum A, spelare(12,82), levande jagande NPC och tappad key(20,82). Startlägena överlappar inte. RIGHT flyttar till(13,82), vilket ger kontakt samma uppdatering som pickup blir möjlig. Ingen NPC-förflyttning hos den testade kontakten; kvoten pekar på en död individ.

| Start | Final C, nytt negativt kontrollprov | Final D, nytt omprov |
|---|---|---|
| 0 poäng, 1 liv | 50 poäng, 0 liv | 0 poäng, 0 liv |
| 450 poäng, 1 liv | 500 poäng, 1 liv; felaktigt extraliv | 450 poäng, 0 liv; GAME OVER |

Samma prioritet testades från 1, 2 och 3 liv vid både 0 och 450 poäng. Final D delar inte ut den otillåtna +50-bonusen, extralivet eller en ny BEST. Redan intjänad poäng och BEST bevaras. D:s RoomDone=2 behåller dödsutfallet och ger ingen exitbonus/progressionsökning.

Bevisen är riktade initiala RAM-fixturer följda av riktig joystick och verklig Gopher-CPU/TIA. De beskrivs inte som naturliga kallstartsrundor. Den ursprungliga arrival-situationen har giltig icke överlappande start och kontakten skapas av input.

## H2: ny nyckel under stillastående spelare – PASS

Carrier Life=1 på spelarens(12,82), KeyState=0, inga rörelseknappar:
- C: Life går till0 och KeyState direkt till2, poäng50 under samma uppdatering. Felet reproducerades igen.
- D: Life går till0, KeyState=1, poäng0 efter skapandeuppdateringen.
- Nästa överlevda uppdatering utan rörelse: KeyState=2, poäng50. Ytterligare uppdatering ger ingen dubbel bonus.

En extra fixtur kombinerade färskt drop och dödlig kontakt: D normaliserar nyckeln till1, delar inte ut bonus och behåller dödsutfallet. Vanlig rörelsebaserad pickup och efterföljande uppdateringar passerar också.

Källan använder KeyState=3 endast som tillfälligt ”skapad denna uppdatering”. DeathTicks skapar3 på aktiv uppdateringsväg. Alla dessa vägar går genom FinishEvents innan renderern återinträder; LSR normaliserar3→1 även om Touch har satt död. ResetGame/InitRoom nollställer nyckeln. Menyvägar skapar inte3. En färsk key kan inte legitimt utlösa pending unlock/exit, eftersom VerticalDoor kräver KeyState=2. I samtliga34 nya D-fixturresultat saknas utläckt state3. Detta är källgranskning och riktade körningar, inte en formell modellkontroll av alla möjliga RAM-korruptioner.

## E1: staged unlock/exit och skottprioritet – PASS i angivna fixturer

D har följande pending-tillstånd i befintliga RoomDone: 0=ingen händelse,1=väntande exit,2=död,3=väntande upplåsning. Touch kan ersätta1/3 med2. CommitPending gör ingen belöning vid2, verkställer upplåsning vid3 och exit vid1.

Alla fyra kartor A/B/C/D och båda aktuella dörrkanterna testades med:
- vanlig fysisk sista passage och +100 när inga överlevande återstår;
- överlevande kontakt som stoppar exitbonus;
- skott som förstör den kontaktande NPC:n före kroppskollision;
- samma skott men ytterligare överlevande hunter som fortfarande dödar;
- upplåsning med respektive utan dödlig kontakt.

En normal fysisk utgång med fem överlevare gav +175 en gång. De separata ärvda dörrproven kördes också på D och kontrollerar låst dörr, fel kant, upplåsning, svart öppning och fysisk passage.

**Nåbarhetsgräns:** E1-gränsproven injicerar tillstånd. Den nedre dörrens hunter y160 är inte en laglig gångposition för en8x9-NPC; y159 är den normala nedre gränsen och ger inte kontakt med spelare y168 efter slutsteget. Vid den övre dörrens y8-hunter finns överlapp redan före spelarens sista steg1→0. Fallet med ytterligare hunter är också en artificiell samtidighetsfixtur. Dessa prov visar prioriteringsgrenarna, inte att en sådan färsk kontakt naturligt uppkommer på respektive kant. Inget naturligt E1-fel eller universellt nåbarhetsbevis påstås.

Gameplay leder nu även ett ”door handled”-utfall genom StepShot. Detta gör att ett redan aktivt skott avgörs före kontakt och slutbelöning. C:s konvention att inte flytta NPC på själva sista passageuppdateringen bevaras. På normala mellanliggande dörrsteg fortsätter uppdateringsvägen enligt den granskade koden.

Wait173:s rapporterade -45 mot C ska inte betraktas som regression: ett pågående skott avgörs före exit, vilket ger -30 för kill och -15 för en färre överlevare. Arkivets faktiska slutresultat är95 mot tidigare140. Den exakta händelsetolkningen följer källändringen och utvecklarens händelsespår; denna audit har inte gjort en ny bild-för-bild-AV-jämförelse av hela wait173.

## H3: stack och 128-byte-RIOT – PASS riktat, globalt bevis öppet

Den nya observatören bevakar både nästa SP-nivå och nivån två steg ned, vilket fångar blandade PHA/JSR-vägar.

| Prov | C, observerat | D, observerat |
|---|---:|---:|
| Samma normala +175-exit | 9 byte, SP=F6 | 6 byte, SP=F9 |
| Hela nya eventmatrisen | 9 byte i negativ kontroll | högst7 byte, SP=F8 |

D:s sjubytesväg stämmer med pickup→AddScore→PHA→ArcadeBCDAdd. Exitbelöningen ligger på en tail-väg efter att Gameplay/VerticalDoor återvänt och behöver därför inte C:s djupa anropskedja.

SP=F8 betyder att observerade stackskrivningar ligger på F9–FF. F6:s persistenta musikfas skyddas i dessa prov; varken F6 eller F7 skrivs av stacken. I C:s niobytesexit skrevs F7–FF, inte F6. Det äldre ”6 byte överallt”-påståendet är fortfarande ogiltigt som historiskt mätresultat.

D tillför inga RAM-variabler. KeyState och RoomDone återanvänds i sina befintliga byte. Granskningen av RIOT-livstider från C gäller för oförändrad renderer och ljudbank: planerar-/delay-listor återanvänder minne efter avslutad planering; TX/TY är simuleringstemporärer; D:s Touch läser nu PX/PY direkt efter NPC-uppdateringen. BEST-svansarna C8/CF/D6 är fortsatt skyddade och score/RNG ligger E0–E4. F6 är musikfas; DF är packad ljudhändelse/timer. Hela fysiska RIOT är128 byte inklusive stack; 0180–01FF är en spegling, inte mer RAM.

Inget formellt universellt stack-/aliasbevis har producerats. Källgranskade aktiva anropskedjor och nya native-prov visar ingen ny konflikt. Att en oprövad väg aldrig når djupare än7 markeras därför INCONCLUSIVE, inte en uppmätt global garanti.

## Byggning, CPU och raster

Två självständiga native DASM-byggen matchar exakt beställd D-hash och varandra. Med event-priority avstängd reproduceras exakt C-hash90c1b4e55da037e12baa970628b7ef9ba9c345f4d644390003f87806845809a3. Faktisk binärjämförelse: ändrade byte per bank [0,0,1050,0]. Alla tre övriga banker är byteidentiska, inklusive fryst musik och båda videobanker.

Fyra nya stock Gopher-körningar seed911/313/101/1223 gav40000 steg,39908 kontrollerade262-radersbilder och0 avvikelser. Varje historisk serie exkluderar sina första23 bilder;92 exkluderingar är inte redovisade som uppmätta262. Fem RESET-händelser per serie bevaras.

Nytt exakt deadline-vittne seed911, steg3882: FR3881/SL257/CL−47, PC F264, INTIM=0x01, remn=0x1F, TIMINT=false. Mappade ROM-opkoder [AD,84,02,30,02,D0,F9,4C] jämfördes med video-bankens faktiska bytes för att inte feltolka en PC-träff i en annan bank. Efterföljande ram262. D har fem cykler mindre delräknarmarginal än C:s remn=0x24 men är före expiry i detta vittne.

De oförändrade videobankerna, riktade pixel-/dörrprov och nya regelbundna ramar ger ingen observerad rasterregression. De bevisar inte universellt högst76 cykler på varje tänkbar scanline eller alla kombinationer av overscan/VBLANK. Global WCET och oprövade timer-wrap-vägar förblir INCONCLUSIVE.

## Övriga självständiga regressioner

- 860 native CPU-väggfall;262144 geometripar i källmodell.
- 32 verkliga joystickprov av delvis blockerade diagonaler, alla kartor och fyra diagonaler, X respektive Y blockerad:32/32.
- Alla fyra banklägen vid reset; native spelstart och riktiga skärmbilder.
- Alla fyra låsta/öppna dörrar och fysiska passager.
- Poängtak65535, poängstraff/BEST, GAME OVER, FIRE-omstart och konsol-RESET via verkliga CPU/TIA-fixturer.
- Faktiska ROM-instruktioner i py65:65535 Random-steg och65535 ChooseCarrier-starter;61440 accepterade formuppdelningar,5120 joint outcomes exakt12 vardera. Max ChooseCarrier154 cykler i den direkt anropade rutinmätningen.
- 65536 relativa X/Y-par för Overlap;33 poängfall;96 progressionsfall med ingen direkt kartupprepning, ingen tierökning på död och cap11.
- Alla66 extralivströsklar500…65500 plus66 återpassager utan dubbelliv; högst69 intjänade/startliv i denna CPU-modell.

CPU-only-proven är inte TIA-prov eller bevis för en verkligt uniform tidssamplad seedfördelning. Den ändliga fulla LFSR-domänen och direkt CPU-konformans visar de matematiska egenskaper som faktiskt mätts.

## Stella, renderer och fryst ljud

En egen stock Stella6.7.1+dfsg-1build2-körning lyckades på Ubuntu24.04/Xvfb med exakt D-hash. Sju giltiga320x228-bilder av titel, start, fyra riktningar och skott granskades visuellt och sparas med SHA-256. Detta löser den tidigare praktiska Stella-startblockeraren för Actions-miljön. Det är ett röktest med ljudet avstängt, inte Stella-rastercertifiering, ljudbedömning eller Atari/RetroN77-PASS.

Rendererbankerna och musikbank1 är binärt oförändrade mot C. C:s FinalPlan och 2-på/1-av-fas ändras inte; det tillfälliga nyckeltillståndet normaliseras före rendererinträde. Ingen mask, musikdesign, AI, hastighetskurva12/20/30/40 eller mapper ändrades av HEALTH. O1 tillåter verkligt pixelöverlapp; det tillåter inte en ny generell synlighetswaiver.

Utvecklarens D-referens rapporterar3491 frames, en legitim publik tillståndsskillnad och en rasterförändring för fördröjt färskt drop; maxfrånvaro4 och ensam-noll-vit2 består. Bassregister är enligt utvecklarens AV-underlag oförändrade; fyra kanal0-registerrader förskjuts med legitim pickup. PCM är inte bitidentisk. Denna audit har verifierat oförändrade binärbanker och nya native regel-/spelbilder men inte återberäknat hela D:s lagrade rå-AV-ström eller lyssnat subjektivt. Dessa AV-siffror tillskrivs därför utvecklaren. Ljuddesignens integritet är source/bank PASS; full ny PCM-/läsbarhetsbedömning INCONCLUSIVE.

## Återgranskade utvecklarbevis

25 faktiska Actions-artefakter från nya HEALTH-körningar och de tidigare D-regressions-/Stella-körningarna hämtades och kontrollerades mot respektive artifact-digest och ZIP-CRC. Det omfattar samtliga17 artefakter i utvecklarens D-kampanj och dess separata Stella-artefakt.

Utvecklarens tio stressloggar visar99770 regelbundna262 och0 bad. Sex naturliga loggar visar25482 regelbundna ramar av25488 totalt,33 exits och följande slutresultat:
wait24:5 exits/145p; wait53:5/270p; wait89:4/150p; wait127:8/380p; wait173:7/95p; wait211:4/50p,11003 frames,2 liv kvar vid tidsgränsen.

Dessa är oberoende återlästa arkiv, inte nya HEALTH-spelpopulationer. Nionde naturliga exit har inte visats. Arkivkontrollen ska inte förväxlas med att hela officiella67,9MB Drive-ZIP:en återhashats; den råfilen materialiserades inte i den frånkopplade lokala miljön.

## Domänstatus och fortsatt hantering

| Domän | Status |
|---|---|
| H1/H2 och tidigare blockerande eventprioritet | PASS i nya självständiga omprov |
| E1/unlock/exit/shot-prioritet | PASS riktat; naturlig gränsnåbarhet ej visad |
| H3-korrigerad stackobservation och skyddad F6 | PASS observerat; globalt bevis INCONCLUSIVE |
| Exakt tvåfaldig build, F6, bankintegritet | PASS |
| Gamla rasterfel och seed911-deadline | PASS ändligt; global WCET INCONCLUSIVE |
| Vägg, dörr, reset, delvis blockerad diagonal | PASS angivna native-prov |
| CPU-RNG/livströsklar/poäng/progression | PASS angivna CPU-domäner |
| Stella | PASS begränsat röktest |
| Ny full AV-/pixelstatistisk återberäkning | INCONCLUSIVE; oförändrade banker verifierade |
| Fysisk hårdvara, subjektiv balans/läsbarhet, nionde naturliga exit | NOT_RUN/INCONCLUSIVE |

MAIN XIII kan mottagningsgranska D som tekniskt reparerad kandidat inom detta HEALTH-scope. Inget nytt blockerande fynd kräver en ytterligare ROM-reparation utifrån dessa prov. Separat oberoende VERIFICATION och användarens fysiska spelprov återstår på exakt vald hash. En framtida annan ROM, inklusive en separat Render-Aware AI-trial, är ett nytt granskningsobjekt och måste få sina egna tekniska kontroller. Den trialen har inte startats här.

## Reproduktion, verktyg och publicering

Ny självständig huvudkörning: https://github.com/Odourman/let-me-out/actions/runs/46963774446
Ny Stella/diagonal-körning: https://github.com/Odourman/let-me-out/actions/runs/46964232913
Artefakt-/deadline-kontroll: https://github.com/Odourman/let-me-out/actions/runs/46965149577
Kontrollen upprepades även med begränsad historikhämtning i46965498172; samma produktkälla.

Native DASM Ubuntu-paket2.20.15~20201109+really2.20.14.1-2. Stock Gopher2600 v0.57.2, verifierad binär-SHA256801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da. py65 1.2.0. GitHub/Drive/Actions lästes och användes direkt. Stella kördes faktiskt, inte bara installerades.

Bygg i en separat kopia av källcommitten, eftersom verktyget genererar include-filer:
python3 build_finish.py --polish --new-gait --aggression 5 --fast-box --animation-polish --curve-audio --music-v4 --fair-key --dual-priority --fast-touch --event-priority --dasm /path/to/dasm --out /tmp/health-final-d

Bevisbilagan innehåller de nya exakta testvektorerna, observerade tillstånden, CPU-resultaten, källkoden och fulla workflow-recept. Kritiska råloggar, native listningar och körbara D/C-ROM:ar finns i det permanent frysta GitHub-paketet HEALTH_FINAL_D_NATIVE_EVIDENCE.zip:1347810 byte, SHA256 d61578e3823e3fe51b99710e797ba71dea71198924f19b4b90f0a913b3d3b716. De långa stressråloggarna finns i identifierade Actions-artefakter med digest i bilagan; de är inte ett nytt slutligt produktpaket.

Rapport i projektets Drive: https://docs.google.com/document/d/1LanX-VxxOp8dtJO-1ecndw-MPquEmujyo3n8h6K7g3E/edit
Reproducerbara bevis och testkod i Drive: https://docs.google.com/document/d/15M84KOwRNAPxorAhqzHpXPGjX2lLh5SyfWzoEA6HwPk/edit
Auditgren: https://github.com/Odourman/let-me-out/tree/audit/health-final-d-20261202/health-final-d-audit

Råloggarna behåller SIGTERM→SIGKILL/status−9 vid debuggerstängning. Testassertions och färdiga sammanfattningar avgör respektive testutfall; cleanup märks inte om till ett produktfel.

HEALTH stoppar vid denna leverans. Ingen merge, release, PAL-/mapperändring, formell G5-stängning eller produktpromotion har gjorts.
