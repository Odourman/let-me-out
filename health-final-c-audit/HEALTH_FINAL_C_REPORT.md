# LET ME OUT! – HEALTH FINAL PRODUCTION AUDIT

Datum: 2026-12-02. Till MAIN XIII. **HEALTH_FAIL_EVENT_PRIORITY – ingen produktpromotion.**

Arbetsorder: https://github.com/Odourman/let-me-out/issues/31#issuecomment-7351500094
Källcommit: `84f1dde77609ee88844ca48eda4f149dc8a2c892`.
Binärcheckpoint: `31b551e8c9b5698a85746a4bfe001b7aaa8ea273`.
ROM: 16 384 byte, standard F6, NTSC, SHA-256 `90c1b4e55da037e12baa970628b7ef9ba9c345f4d644390003f87806845809a3`.

## Beslut och blockerande fynd

Final C klarar de nytillkomna bygg-, raster-, kollisions-, diagonal-, RNG- och dörrproven inom deras angivna domäner. Den får ändå **FAIL**: två reproducerade avvikelser från K1 och den godkända händelseprioriteten återstår. De är inte visade som nya regressioner från C; samma gamla spelordning finns före C. Oförändrade offentliga tillstånd mot V4c bevisar därför inte korrekt spelregel.

Ingen produktionskod, ljuddesign, spelregel, fryst ROM eller historiskt bevis har ändrats. Auditfiler och provskript publiceras separat. Oberoende VERIFICATION och verklig hårdvara är inte utförda; G5_FORMAL_OPEN kvarstår.

### H1 – FAIL, blockerande: upptagningsbonus före dödlig kontakt

Godkänt originaltillägg `docs/APPROVED_EDGE_CASE_DECISIONS_K1_E1_2026-11-15.md` kräver att dödlig kontakt hindrar ännu ej intjänad nyckelbonus. G5S bevarar uttryckligen K1/O1/E1 och originalets samtidighetsregler. Ingen senare uttrycklig ändring av denna prioritet hittades i de genomlästa Issue31-kommentarerna. Senare FIRE/BEST/menu-regler är däremot uttryckligen bevarade, bland annat i kommentar 7342261371, och bedöms inte mot den gamla RESET-only-regeln.

Minimal riktad fixtur i faktisk Gopher2600, oförändrad Final C:

- Aktivt rum A, spelare (12,82), levande jagande NPC på (20,82), tappad nyckel på (20,82), kvot 1 riktad mot en död NPC. Startpositionerna för spelare och levande NPC överlappar inte enligt spelets 8x9-kollision.
- Riktig joystick RIGHT flyttar spelaren till (13,82). Då inträffar nyckelkontakt och dödlig NPC-kontakt under samma uppdatering.
- Vid 0 poäng/1 liv blir resultatet **50 poäng, 0 liv, RoomDone=2**. Kravet är 0 poäng/0 liv.
- Vid 450 poäng/1 liv blir resultatet **500 poäng, 1 liv, RoomDone=2** och nästa rum startar. +50 utlöser extraliv före döden. Kravet är 450 poäng/0 liv och GAME OVER.

Orsak i fryst `logic.asm`: `LogicUpdate` anropar `KeyPickup`, därefter `MoveNPC` och `Touch` (källrader 314–316). `KeyPickup` har redan lagt till poäng, extraliv och BEST när `Touch` avgör döden. Detta är inte bara en presentationsskillnad.

Bevis: `event-priority-arrival.jsonl`, `confirmed-findings.json`, `event_priority_arrival.py`. RAM-fixturen, varje POKE, joysticktransaktion, CPU-transport och resultat finns i råloggen. Detta är ett riktat reproduktionsprov med initial RAM-fixtur, inte en påstådd naturlig kallstartrunda. Själva händelsen drivs av riktig joystick och verklig CPU-kod.

### H2 – FAIL: nyckeln skapas och tas i samma uppdatering

K1 kräver tidigast nästa logiska uppdatering när nyckeln uppstår under en stillastående spelare. Fixtur: bäraren på spelarens (12,82), `Life[0]=1`, `Carrier=0`, `KeyState=0`, övriga NPC döda, inga styrknappar, 0 poäng. Efter en enda speluppdatering är `Life[0]=0`, `KeyState=2`, poäng=50. Nyckeln fick aldrig ett mellanliggande uppdateringstillstånd som tappad nyckel.

Orsak: `DeathTicks` (källrad 310) skapar nyckeln före samma uppdaterings `KeyPickup`. Förväntat efter denna uppdatering: KeyState=1, poäng=0; först följande överlevda uppdatering får ge upptagning. Samma rålogg innehåller båda tillstånden.

### H3 – mätfel: stacken är minst 9 byte, inte rapporterade 6

Ny fysisk utgång med fem överlevare gav +175 och 262 rader. Gopher stoppade vid `SP=$F6`, PC `$F96E` (ArcadeBCDAdd), FR24/SL234/CL−68. Anropskedjan är LogicUpdate → Gameplay → VerticalDoor → AddScore → PHA → ArcadeBCDAdd: 2+2+2+1+2 = **9 stackbyte**. CPU-emulering av samma verkliga ROM-väg gav också 9 byte och korrekt poäng.

Den gamla `stack_replay_v.py` sänker en exakt SP-tröskel med två. Efter SP=$F9 går PHA till $F8 och JSR till $F6: tröskeln $F7 träffas aldrig. Därför är tidigare 6-byte-uppgift inte ett säkert tak, ens för en inspelning som innehåller utgångar.

De nio byte som faktiskt skrivs ligger på fysiskt RIOT `$F7–$FF`; minsta SP är $F6, vilket inte betyder att $F6 har skrivits. `$F7` är historiska EffectId/BridgeX, som inte används som levande event-ID under MUSIC_V4. Ljudfasen på `$F6` bevaras i detta prov. Ingen stackkorruption har visats. Källgranskade aktiva anropskedjor har denna 9-byte-topp; universellt maskinbevis för alla instruktionsvägar lämnas **INCONCLUSIVE**, inte ett upprepat 6-byte-PASS. Återanvänd aldrig $F7 som persistent ljud- eller spelvariabel utan ny livstidsgranskning.

Bevis: `stack-exit-corrected.jsonl`, `stack_exit.py`, `cpu-lifecycle.jsonl`. Mätaren fångar både möjliga nästa djup, inte bara varannan SP-nivå.

## Resultat per domän

| Domän | Status | Faktiskt underlag och gräns |
|---|---|---|
| Exakt identitet och reproducerbar byggning | PASS | Två egna DASM-byggen och arkiverad Git-binär byteidentiska, rätt hash och 16KiB. |
| F6/reset/bankinträden | PASS riktat | Reset från alla fyra banklägen, verklig bankväxling och samma native bild; vektorer `80ff80ff80ff` i alla banker. |
| Raster | PASS ändligt, global WCET INCONCLUSIVE | Egna seed911/313: 20 000 steg, 19 954 uppmätta 262-radersbilder, inga fel. Inkluderar gamla felstegen 3882/3892. |
| Timer vid gammalt seed911-fel | PASS för vittnet | Egen återspelning: verklig bank0 Overscan PC F264 vid FR3881/SL257/CL−62: INTIM=01, remn=24, TIMINT=false. Full ram 262. |
| RIOT/stack | PASS riktat, globalt INCONCLUSIVE | Livstidsgranskning nedan; ny observerad stack9. Inget extra RAM allokerat. |
| Väggkollision | PASS angivet domän | Egen körning 860 native CPU-fixturer; 262 144 kart-/bytekoordinater i geometrimodell. |
| Inlinad Touch-predikat | PASS villkorsekvivalens | Samma modulära unsigned AABB-beräkning; verklig 6502 Overlap testad för 65 536 relativa X/Y-par. Native kontaktfall körda. Händelseordningen är separat FAIL. |
| Delvis blockerade diagonaler | PASS riktat | 32 egna verkliga joystickprov, alla 4 kartor ×4 diagonaler ×X/Y blockerad; fri axel rör sig, blockerad står kvar, 262. |
| Dörrar och fysisk passage | PASS riktat | Fyra kartor, låst/öppen, fel kant blockerad, 256 svarta öppningspixlar, bonus först vid passage. |
| Key/NPC/player/shot-raster | PASS riktat | 120 nya fixturbilder, 1120/1120 förväntade nyckelpixlar; inga extra vita/gula/guld/bruna eller saknade PF-/spelarpixlar med rätt versionsorakel. |
| Naturlig synlighet | PASS återberäkning, läsbarhet INCONCLUSIVE | Alla3491 native rasterhashar kontrollerade; exklusivt pixelorakel ger exakt utvecklarens JSON. Fyra bilders maximal frånvaro i referensen, ingen exklusiv partiell mask. Ingen global flimmerwaiver. |
| RNG | PASS CPU-domän, spelmässig seedfördelning INCONCLUSIVE | Faktisk ROM i py65: hela65535-cykeln, alla65535 starter genom ChooseCarrier, alla61440 accepterade formuppdelningar,5120 kombinationer exakt12. ChooseCarrier max154 CPU-cykler i denna rutinmätning. |
| Poäng, liv, BEST, progression | PASS delprov / FAIL prioritet | Saturering65535, golv/straff/BEST/reset,33 CPU-poängfall,66 livströsklar med66 återpassager utan dubbelliv,96 riktade progressionfall. H1 bryter ändå utdelningsrätten. |
| Ljuddesign/integritet | PASS jämförelse, ingen ny estetisk bedömning | Musikfil och hela bank1 identiska mot V4c;3491 faktiska registerrader identiska. Egna event-/resetprov64 regelbundna frames. Subframe PCM-skillnad redovisas nedan. |
| Stella | INCONCLUSIVE / hostblockerare | Stock6.7.1 kördes; Xorg kan inte öppna sockets. SDL dummy ger boundsfel och ogiltig svart debuggerbild. Ingen Stella gameplay-PASS. |
| Hårdvara, mänsklig läsbarhet/balans, nionde naturliga exit | NOT_RUN / INCONCLUSIVE | Ingen Atari/RetroN77 tillgänglig. Utvecklarens sex serier når högst8 exits. Riktade sena tierprov är inte naturlig överlevnad. |

## RIOT och livstider

RIOT är **128 fysiska byte totalt**, inklusive stack. 0180–01FF är en spegling, inte ytterligare minne. Följande tabell beskriver den aktiva Final C-konfigurationen; historiska alternativa kernels i källan är inte samtidigt aktiva.

| Adresser | Användning och livstidsvillkor |
|---|---|
| 80–88,90 | Spelare, riktning, skott, jakt, FrameClock. Aim innehåller även godkänd gångfas. |
| 89–8F | P0-pekare/rasterfält och TX/TY/Tmp/Tile; renderer och simulering i skilda faser. Map-funktioner tilldelar sina temporärer före läsning. |
| 91–A4 | Fem individuella NX/NY/NDir/Life. NDir:s bitar lagrar form/gång/riktning/retry. Menyn använder NPC-koordinater som sifferbuffert; InitRoom återställer dem före spel. |
| A5–A9 | Actor/Quota/TryDir/Retry och progressionsräknaren CapStart; renderer använder döda temporärer men inte progressionsräknaren. |
| AA–B3 | Binärpoäng, liv, RNG-lo, bärare, key/drop/unlock/roomdone. |
| B4–D6 | Fem-/nyckelköer och vaktvärden. BA är RoomNumber; C8/CF/D6 är BEST. Nyckeln skapas först när bäraren tagits bort: högst fyra kvarvarande + key, inte sex logiska aktörer. BEST-svansen får inte fyllas som sjunde objekt. |
| D7–DE | P1/map/sort/planner/RoomPFBase; MapPtr och MapSavedY byggs före kollision; PF-bas sätts på retur och i video. |
| DF–E4 | Packat ljud-ID/timer, tre BCD-byte, LifeGate, RNG-hi. Äldre Blocked-array är ersatt av NDir-bit. |
| E5–F5 | Plannerlista, fine/delay/setup-köer och PlanOrigin. Kandidatlistan blir död innan delay-listan återanvänder samma utrymme. |
| F6 | MUSIC_V4-fas, persistent under aktivt spel, återställs vid init/stopp. |
| F7–FF | Observerad maxstack9. F7:s historiska EffectId/BridgeX är dött i aktuell ljudkonfiguration. F6 får inte räknas som ledigt stackutrymme. |

F6-stubbarna byter bank på FFF6/7/8/9 och fortsätter på matchande PC i målbankslayouten. Audio växlar bank2 FA90→bank1 FA93 och bank1 MusicReturn→bank2 FA99; samma stackram återanvänds. Planner växlar från video vid FFA1 och väljer retur till bank0/3 efter RoomNumber. Reset tvingar bank0 vid FF80 före VideoReset. Aktiva start-/returstubbar och gemensamma adresser granskades mot native listningar och binärbyte. Inga nya hotspots eller mapperändringar.

## CPU, timer och bevisgränser

C:s borttagna döda EndShotAlarm-scan påverkar inte MUSIC_V4:s nya ticklogik; sistakill, eventpreemption, reset och omstart passerar nya native eventprov. Touch:s C-semantik är samma predikat men mindre anropsarbete. 613 ROM-byte ändras mot V4c, samtliga i bank2; övriga tre banker exakt lika.

Overscan väntar på INTIM=0 eller negativt värde. Det hindrar äldre negativ wrap från att vänta en hel timerperiod, men är inte bevis att varje tänkbart överdrag är säkert; ett större positivt wrap kan fortfarande vara farligt. WaitBlank saknar motsvarande allmänt överdragsbevis. Rasterkodens Position-fördröjningar och sena HMOVE ligger i oförändrade videobanker; de egna körningarna och native pixeljämförelsen bekräftar de prövade vägarna. Ett universellt <=76-cykel-/full-frame-WCET-bevis görs inte av stabila ramar eller assemblerns ORG-gränser. Den snäva verkliga timerreserven vid seed911 är ett kvarstående regressionsmål vid varje reparation.

Utvecklarens samtliga16 CI-arkiv har hämtats i det kompletta Drive-paketet, CRC-testats och loggsammanfattningarna räknats om: tio stressserier ger99 770 uppmätta262,230 initiala exkluderingar; sex naturliga serier25 482 regelbundna ramar och33 utgångar. Dessa är **återgranskade utvecklarbevis**, inte nya körningar av HEALTH. De egna19 954 stressramarna hålls separat. Seed101/1223 återgranskas via verkliga arkiv; de har inte körts om i denna session bara för att öka antal.

## Synlighet och ljud

Alla3491 native rasterhashar räknades om. Samma actor-exclusive-orakel kördes om och hela resultatet blev bytevärdesmässigt samma JSON-data:8254/10433 exklusivt synliga levande observationer, maxfrånvaro4 per individ, inga exklusiva partiella masker, två bilders längst ensam-noll-vit-serie. De sex delvis synliga nyckelbildernas saknade pixlar är exakt faktiskt vita/gula överlapp; inga oförklarade saknade pixlar i dessa sex. Det innebär inte att nyckeln syns under varje tappad frame:183 av274 synliga,177 hela. Avsiktlig2-på/1-av vid60Hz ger20Hz-cadens. Referenskontaktbilden visar originalraster även vid gamla negativa index. Mänsklig läsbarhet och generalisering till alla tillstånd är fortfarande öppna.

V4c-originalarkivet hämtades och CRC-testades, SHA256 `c63b2ae92dfe235b27bede6f8278546145e3c8e98455443c3af54ec2a7a6c4a7`. Final C-paketet har857 poster, CRC samtliga godkända, SHA256 `e70636a9ee829bbd2f6626493d4d2c141b2009e1e509439f7ca26a5175d9ca3c`.

Oberoende ny jämförelse av faktiska arkivbytes:3491 offentliga tillståndsrader lika,3491/3491 registertupler lika,112 raster ändrade, samma inputfil. Raw-kanalerna har1 828 841 samples vardera;105 873 samples skiljer på kanal0 och2 på kanal1. Detta är inte bitidentisk PCM. Musik-/ljudbank1 är bitidentisk och förskjutningen följer ändrat CPU-arbete i bank2; oscillatorhistorik/subframe-tid är rimlig förklaring, inte en ny avsiktlig ton-/volymändring. Ingen ny subjektiv lyssningsacceptans ges. Final C-WAV:s1 828 760 samples är exakt raw-PCM efter81 uppstartssamples; PCM-SHA256 `ef3a6bb67e1d137af6c529f9837e8a91f8e0f1079db58b16b008c7ad063b32ff`, peak7561, ingen clipping. Ingen ljudsyntes eller behandling utförd.

## Kontrollerad reparation som MAIN kan delegera

Utgå från exakt Final C, ny isolerad ROM DEVELOPMENT-checkpoint. Reparera händelseprioritet, utan ny ljuddesign eller balansändring:

1. En nyckel som blir skapad i uppdateringen ska inte kunna ge pickup samma uppdatering. Bevara synligt drop och exakt en bonus tidigast nästa överlevda uppdatering.
2. Avgör skott och dödlig kontakt med kvarvarande levande NPC före att pickup/exit/extraliv/BEST får slutlig ekonomisk verkan. E1:s exitprioritet ska ingå; denna audit har inte visat en naturligt uppnådd separat E1-failure.
3. Använd en transaktionell händelseordning eller tydliga väntande utfall; flytta inte bara en JSR utan att testa animationstid, sista kill, dörr, NPC-rörelse och ljudhändelser. Bevara nuvarande godkända musik-/eventdesign, sprites, alla spelregler och12/20/30/40.
4. Kör de tre minimala fixturerna med förväntade korrekta resultat, en normal nästa-frame-pickup, en icke-dödlig pickup, samtidig lyckad skottträff, fysisk exit och alla regressionsdomäner. Uppdatera stackmätaren så PHA/JSR-paritet inte kan gömma djup. Återkör gamla seed911/313/101/1223 och jämför V4c-fryst ljud på den nya hashen.
5. Leverera ny verklig ROM/commit/hash och återkom till HEALTH. Därefter separat VERIFICATION på exakt reparerad kandidat samt fysisk användarprovning. Ingen automatisk specialiststart, merge eller release.

## Verktyg och reproduktion

GitHub, Google Drive, Actions: direkt verifierad läs-/hämtningsåtkomst. Officiell Drive-parent `1HJwAJlT0TZpvR93g8MtmpCtg0iZVjw7u`. Original Master Spec och57 beslut hämtade från original-ZIP, SHA256 `f291d07af34e12866cd9785387e8ba1d320aa341b70e9646c28e3e0a78896ff4`; senare uttryckliga beslut används per område. Sex äldre ChatGPT-projektbilagor var otillgängliga och användes inte som auktoritet.

DASM2.20.18, källcommit `e629d260b92dd8d2b5c2ff11cbbc6265ebb46946`, native binary SHA256 `e075c9fd74e509b0f938f26ce5a8565829091fbc032bee833a5de8a2f2786599`. Stock Gopher2600 v0.57.2 SHA256 `801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da`, verkligt exekverat. Stock Stella6.7.1 SHA256 `e1f89b28a26528214f4288498811e1356459ad55498e1e0e00925e876515cee0`, exekverat men grafisk verifiering misslyckad. py65 1.2.0 ger CPU-only-prov, inte TIA-bevis.

Bygg i en separat kopia eftersom originalets buildverktyg genererar include-filer:

```sh
python3 build_finish.py --polish --new-gait --aggression 5 --fast-box --animation-polish --curve-audio --music-v4 --fair-key --dual-priority --fast-touch --dasm /path/to/dasm --out /tmp/health-final-c
```

Workflow-filen just i källcommit84f1dde använder fortfarande B-hashen och saknar fast-touch; det är inte det exakta C-receptet. Senare Actions46918252514 testade rätt C. Receptet ovan reproducerades två gånger här.

Reproduktionsskripten och `REPRODUCE.md` hör till auditpaketet. Råloggarna behåller SIGTERM→SIGKILL/status−9 vid debuggerstängning; färdiga assertions och sammanfattningar skiljs från processens cleanup. Tidiga felaktiga oracle-/menyfixtures och första stackmätaren sparas som negativa testinfrastrukturspår, och räknas inte som produktfel. Det korrigerade aktiva arrival-provet är auktoritet för H1/H2.

HEALTH har genomfört auditens auktoriserade omfattning och stoppar vid denna leverans. **Final C är inte friskförklarad. MAIN XIII behöver en kontrollerad reparation av H1/H2 före nästa slutkandidat.**
