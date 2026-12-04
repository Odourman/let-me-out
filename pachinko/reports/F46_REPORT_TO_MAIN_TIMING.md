# LET ME OUT! — PACHINKO STRESS TEST I → MAIN XIV / ROM DEVELOPMENT VIII
## F4.6 — reproducerbara P1-timingfel, CPU-fasisolering och avgränsad disposition

**PACHINKO_STRESS_FAIL.** Fyra utvalda naturligt nåbara rasterfel är exakt återspelade och kontrollerade med motprov. Detta är ett avgränsat diagnostiskt FAIL för F4.6, inte ett fullständigt testgodkännande eller ett påstående att hela miljonkampanjen slutförts. Ingen produktionskod ändrad.

### 1. Identitet och auktoritet
- F4.6: d66289f296ff6145555082448be449ec4e455d12 / SHA-256 3856427a9eba945fe8fd6b5658c7bb822a0560afdaecd09cf74872dfb9c5bf31.
- F4.5 V2: 21f293239067faf5b25c2267408a9aeb1785c6fb / SHA-256 6279503994dad144e66c9ac84c02afa483b74622c8126d65fd5278b670abef2e.
- Båda 16384 byte. Native DASM-reproduktion i egen Actions-körning; faktiskt hämtade bygg-ROM:ar omhashade lokalt, MATCH. Pinned stock Gopher2600 v0.57.2, F6. Ingen POKE i de redovisade naturliga proven.
- F4.6-arbetsorder #7425483750; developer receipt #7426253027; tidigare Pachinko intake #7426885800 och delrapport #7427006309. F45 skyddad reserv. G5_FORMAL_OPEN; INDEPENDENT_VERIFICATION=NOT_RUN; PRODUCT_APPROVAL_BLOCKED.

### 2. Faktisk omfattning
Pilot (47445186633): 50 avslutade sessioner, 70 289 STEP FRAME, 65 645 aktiva gameplaybildrutor, 70 220 reguljära 262, 50 startup35, 18×263 och 1×264. 19 sessioner med rasterfel, 10 unika felgivande inputhashar. Alla tio aggressiva sessioner samma inputspår; survivor också ett identiskt inputspår över fröetiketterna. Inte 50 oberoende unika spår. 17/19 fel i rum3 och 2/19 i rum1; korrelation med nedre dörrkartor, inte kausal dörrdiagnos. 15 exit-pending transitions, inte universellt bevisade fysiska exits.
| Policy | Aktiva | Felgivande sessioner / 10 |
|---|---:|---:|
| Blind | 12159 | 4 |
| Panic | 11416 | 5 |
| Guided (RAM-informed) | 15000 | 0 |
| Aggressive (RAM-informed) | 12070 | 10 |
| Survivor (RAM-informed) | 15000 | 0 |
| Summa | 65645 | 19 |

Separat legacy seed777: 10000 step calls, 9977 reguljära262, inga fel; äldre active-mått inte sammanräknat. Historiskt felarkiv 7120 från Drive CRC och SHA256 90581e691e14480710451f0657a08f1bce15f90a5338a118fbaa914a1b233669 kontrollerat. 12507 kommandohändelser (7119 STEP FRAME före slutinput/debugger) regenererades med exakt prefixhash 204ebfe6373c182c567df270d3d24720eec06199858615a29fe318be377d1d55. Parat historiskt prov: F45/F46 × exact/nofire/neutral/diagonal, 8×7180 steps; 57432 reguljära262, 8 startup35, inga rasterfel. Inte 57432 bevisat aktiva gameplayframes.

### 3. Bekräftade naturliga P1-felvittnen
| ID | Inputspår | Felbild | F46 exakt | F46 neutral slutinput | F45 exakt |
|---|---|---:|---:|---:|---:|
| LMO-PACH-001 | blind4604 | 716 | 264 | 262 | 262 |
| LMO-PACH-002 | aggressive777 | 1305 | 263 | 262 | 262 |
| LMO-PACH-003 | blind777 | 912 | 263 | 262 | 262 |
| LMO-PACH-004 | panic777 | 922 | 263 | 262 | 262 |

Samtliga fyra F46-exakta replays matchar hela originalets loggade RAM före/efter och raster, inklusive felbilden. Neutralmotproven matchar respektive N−1 prefixbilder (715, 1304, 911, 921); avviker först vid ändrad slutinput. F45 samma input och F45 neutral variant ger 262 i samtliga åtta prov, men F45 divergerar tidigare i RAM (första avvikelse bild38,78,118,28 i tabellordning). Detta är en stark inputbaserad regressionsindikation, inte matchad-state-orsaksisolering. Fyra IDs är manifestationer, inte fyra bevisat skilda koddefekter. Övriga sex unika pilotfel kvarstår som bevarade observationsvittnen.

Input SHA-256:
- 001: 20c9218c9db8ebb7904cbed4a3e0ae97b7af815340ef25e4e767235743085d40
- 002: 30c999094b5a8509b4a79501d6a7fbbae700aa023d120f1482c95799ab03636a
- 003: 13530a21e438b46c2ba6f604c53a8f3048f26ec130b71aa3731a980c295924d6
- 004: 796ac6b901812e4a7c60fcc9612037bf06144b918d96dc2fac9963b2c88c2004

### 4. CPU-fasisolering — faktisk emulator, inte statisk cykeluppskattning
8/8 fasjobb färdiga. Använder symboler från exact native DASM, verkliga Gopher PC-breaks, TV FR/SL/CL och RIOT TIMER. Inga RAM-injektioner. Varje prefix verifierat före breakpointinstrumentering; felproven bevarar förväntat RAM-sluttillstånd och raster. Cykler härledda från colorclock-differenser / 3. Intervallen inkluderar allt exekverat arbete och eventuell väntan mellan namngivna gränser.

| ID | Gameplay→MoveNPC exakt / neutral | Extra CPU-cykler | MoveNPC→Touch (båda) | Touch→FinishEvents (båda) | Overscan INTIM exakt / neutral | Frame SL exakt / neutral |
|---|---:|---:|---:|---:|---|---|
| 001 | 1012 / 693 | +319 | 883 | 199 | CC (underflow) / 04 | 259 / 257 |
| 002 | 937 / 87 | +850 | 903 | 165 | 00 / 0D | 258 / 257 |
| 003 | 912 / 696 | +216 | 1013 | 131 | 00 / 03 | 258 / 257 |
| 004 | 910 / 509 | +401 | 964 | 131 | 00 / 06 | 258 / 257 |

Samtliga uppmätta gränser från WaitBlank fram till Gameplay är identiska inom varje par. MoveNPC, Touch, FinishEvents→SkipUpdate (37 cykler) och SkipUpdate→Overscan (24 cykler) har också identiska intervall inom paren. Skillnaden är i Gameplay→MoveNPC. 001 vid Overscan: SL259 CL−65, INTIM=$CC, TIMINT=true; neutral SL254 CL118, $04, false. 004 når Frame med INTIM=$FF, TIMINT=true; 002/003 missar den normala WSYNC-deadlinen även när INTIM fortfarande är noll. Alltså är timerunderflow och scanline-deadline skilda kontroller. Inget belägg för att den aktuella PF2-renderingsreparationen ensam orsakar dessa fyra fel.

### 5. Viktig rotorsaksavgränsning
001: DOWN+RIGHT, P0(56,76)→(57,77), redan aktiv shot (96,79)→(98,79), NPC-rörelse samtidigt.
003: DOWN+LEFT, P0(34,121)→(33,122), shot (42,151)→(42,153).
004: DOWN+LEFT, P0(16,83)→(15,84), shot (14,85)→(12,85).
002: UP+FIRE, P0(84,78) oförändrad, Shot 0→1, ny riktad projektil.
Tre rörelsevittnen har alltså exakt två faktiska delsteg på en fortsatt aktiv projektil. Enbart tredje delsteget är inte en tillräcklig förklaring. Source-reviewed: logic.asm Gameplay/Released (två separata HitBox-anrop vid diagonal), AdvancePlayerGait, StepShot/F44DoubleStep, F44CheckPoint/ShotTarget/F46ExtraStep; ny avfyrning inkluderar FireNewShot/StartHuntAudio/ArcadeSound och muzzle-kontroll. De exakta enskilda instruktionskostnaderna har inte isolerats. F46:s guard för tredje delsteget (fas, INTIM>=25, inte negativt) garanterar inte att alla andra kombinerade vägar hinner klart.

### 6. Rekommendation till MAIN och ROM DEVELOPMENT
P1 är produktblockerande enligt hårda 262-kravet. Prioritera en avgränsad timingreparation av den samlade speluppdateringen, utan att ändra approved controls, NPC count/speed, shot semantics, score, ljud, grafik, maps, mapper eller NTSC. Profilera/optimera exakt de fyra naturliga vittnena och skydda alla tio unika pilotspår. Mät HitBox X/Y, gait, muzzle/shot substeps, target-loop, audio och returvägar med riktade PC-/instruction traces och bankkorrelation. Kontrollera verklig deadline även på INTIM=0. Ändra inte bara timer-/scanlinekravet eller förkasta felbilder. Ett senare separat kandidatbygge måste testas på nytt: exakta inputspår, motprov, F45 matched-state separat, alla åtta skjutriktningar, bred seedad regression och oberoende VERIFICATION. Försök Stella cross-check. Ingen produktpatch auktoriseras eller görs av Pachinko.

### 7. Begränsningar och kvarstående testområden
- Full 1M aktiva gameplayframes, 12 självständiga profiler, adaptive branching/save states, pixel-only/forced diagnostics, poäng-/AI-/död-/dörrorakel, komplett TIA-ljud/pixel/WCET/stack/bankbevis, Stella 6.7.1/7.0 andra-emulator-replay och fem minuters autentisk A/V är inte slutförda av denna kampanj.
- Inga belägg för P0; P0-frånvaro är inte bevisad. P1 timing verifierat av denna diagnostik; inte independent Verification.
- Repro-jobben producerar korta faktiska tysta Gopher-klipp, inte verifierad TIA-ljudinspelning.
- Actions artefakter bevarade. Alla åtta CPU-fasarkiv faktiskt återlästa och CRC-kontrollerade. Försök till Drive-transfer av Actions-ZIP i föregående etapp avvisades av connector; full durable Drive-leverans ej verifierad. Ingen dold pågående chatt-exekvering eller leverans utlovas.

### 8. Reproduktion och evidens
- Pilot + native identitetsprov: https://github.com/Odourman/let-me-out/actions/runs/47445186633
- Historisk seed7120 med mutationer: https://github.com/Odourman/let-me-out/actions/runs/47445732641
- Exakta nya replays + motprov/F45: https://github.com/Odourman/let-me-out/actions/runs/47445897177
- CPU-fasisolering 8/8: https://github.com/Odourman/let-me-out/actions/runs/47446840961
- Diagnostikgren: https://github.com/Odourman/let-me-out/tree/pachinko/f46-adversarial-stress
- Fasworkflow: .github/workflows/pachinko-f46-phases.yml (85f1f5c13e256e47df4b8a68f272649862013325). Replayworkflow: .github/workflows/pachinko-f46-reproduce.yml (2e7fff330334fc4f6f3df641a9272aadcaa0ebb1).
- Artefakt phase-blind4604-exact ID15901116425, neutral15899914890; aggressive exact15899658085, neutral15901305937; blind777 exact15899273512, neutral15901031617; panic exact15900516183, neutral15900042856. Varje ZIP innehåller rålogg, script, summary och screenshot.

**Disposition: PACHINKO_STRESS_FAIL — P1 reproducerat, fasisolerat; enskild instruktionsrotorsak och full kampanj ej slutförda.** Ingen produktändring, merge, release, gate closure eller independent Verification.
