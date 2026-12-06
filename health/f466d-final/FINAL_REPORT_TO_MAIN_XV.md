# LET ME OUT! HEALTH: slutlig teknisk granskning av F4.6.6 D

2026-12-06. **HEALTH_PASS_WITH_LIMITATIONS** inför separat, oberoende VERIFICATION. Inget nytt konkret produktblockerande ROM-fel har reproducerats. De återstående avgränsade kontrollerna är genomförda. Behåll exakt D. Detta är HEALTH:s tekniska bedömning, inte produktgodkännande, oberoende Verification eller releasebeslut.

## Mandat, bas och skydd

Bindande arbetsorder: https://github.com/Odourman/let-me-out/issues/31#issuecomment-7460692624 och komplettering https://github.com/Odourman/let-me-out/issues/31#issuecomment-7462089128. Accepterad delleverans: https://docs.google.com/document/d/1eVjHhzxYzmGtJvB-5mAD9NllW2ZDHteb/edit. Dess ZIP, SHA256 `5be666949810eb19cb103ab4c5f0e3dedfdf00d6f1b6b6cdce9b883214b52e17`, återhämtades och används oförändrad.

Produktionscommit `80dcab4d0767a4c648dee20998db0fd9e0290d3c`; native källcommit `8d36cd4ecfaba3066f1e1d92be0ec021758bb6ce`. F6, NTSC, 16384 byte. ROM SHA256:

`c0e7e27c2ed8aacceac49d2e88a695027afb6ee0483f5e64ea76f31cfdf6a3b9`

Fyra androider, jakthastighet 20/30/40, första extraliv 500, därefter befintligt 1000-intervall, 45 poäng per överlevande. Kartor, grafik, ljud och övriga regler bevaras. Ingen REWARD/LATE36/COMBINED, PAL, mapperändring, merge eller release. Ingen assembler- eller produktionsändring har gjorts. Git-diff för spårade `.asm`, `.inc`, `.py` i native arbetsbas är tom. Nya hjälpskript, dokument och diagnostik ligger på separat gren `health/f466d-final-closure`.

## Vad som är nytt och vad som återanvänds

Den accepterade HEALTH-delleveransens två byggen, faktiska SMOKE_PASS, 41 riktade Gopher-bildrutor och kvalificerade Stella 6.7.1-kontroller återanvänds. PACHINKO VII:s 1497127 aktiva bildrutor upprepades inte.

Ny exekvering i denna fortsättning:

* Stella 7.0 byggd från releasecommit `d55b1aec0d067a4c901a6dcdf81cb8f579685659`, med samma observer-only stdout-patch som PACH VII. Binär SHA256 `91929226dd62fbd2abc7cac85d188498663118ac4c8680a5dbd7b7b87979b329`. Emulator, patch, configure-/byggloggar och beroendelista arkiveras. Ingen emuleringskärna ändras.
* Nio exakta 7.0-sessioner: tre naturhärledda RAM-fixturer, tre neutrala kontroller, W012 D, W012 B och W012 B neutral. Korrekt initialt 120-byte-tillstånd i samtliga. B-negativ ger 263 scanlines; alla övriga 262.
* Ytterligare tre fixturer per Stella-version med numeriska joystickregister både före bildrutan och vid bank 2, Gameplay $F152. Samtliga sex har rätt bank/PC, rätt SWCHA och INPT4 bit 7, 262 scanlines och exakt samma 120 efterföljande arbetsminnesbyte som Gopher.
* 201 riktade Gopher-bildrutor med instruktionsgränsbaserade SP-trösklar, 30 befintliga timing-/cachefixturer i två bildrutor vardera, meny/start, sju ljudhändelsers förlopp, game over och fysisk resetknapp. Dessutom sju riktade ljudprioritets-/restartkontroller. Alla 208 fullständiga bildrutor har 262 scanlines; ny observerad maximal stackbelastning sex byte, SPmin $F9.
* Statisk analys av samtliga 7360 assemblerade instruktionsbyte, 3673 instruktionsstarter, 89 JSR-ställen, bankövergångar och stackoperationer. Alla analyserade instruktionsbyte matchar den frysta ROM:en. 6072 kontrollflödestillstånd utforskas utan obalanserad retur/pop.
* Två ytterligare native DASM-byggen via nytt portabelt reproduktionsskript. Båda är exakt D. Relativt byggmanifest kontrolleras efter flytt till annan katalog: 15/15 filer matchar.

Actions: https://github.com/Odourman/let-me-out/actions/runs/47683391000 (Stella-bygge, nio sessioner, artifact 16001858186) och https://github.com/Odourman/let-me-out/actions/runs/47684700945 (bankmedveten registerkontroll i båda versionerna, artifacts 16002720393 och 16002292754). Testkällornas commits är `29618123c4d0dfc3f49990b6aa43fa19bdb9974c` och `5eb359fb3d21e33fdc4217147a25ad1e34e4703c`.

## Tre naturliga värstafall: exakt jämförelse

|Arkiverad historia / fixtur|Indata|SWCHA|INPT4 bit 7|WaitBlank till timer noll|Fysisk Overscan-reserv|Fysisk FrameTail-reserv|Gopher / 6.7.1 / 7.0|
|---|---|---:|---:|---:|---:|---:|---|
|blind / 46671101 / 21414|LEFT|191|1|59|787|29|262 / 262 / 262|
|corner / 46671102 / 19602|UP RIGHT FIRE|111|0|515|182|27|262 / 262 / 262|
|aggressive / 46671101 / 72|UP FIRE|239|0|363|879|22|262 / 262 / 262|

Cykelkolumnerna kommer från återanvända, exakta Gopher-mätningar. Stella bekräftar raster och tillstånd, inte en separat ny RIOT-cykelmätning. Alla tre initiala 120-byte-fixturer och eftertillstånd jämförs byte för byte. I Stella är INPT4:s oanvända låga bitar exempelvis 48→49 respektive 176→177; endast den fysiskt relevanta bit 7 krävs lika. Fulla numeriska värden sparas. Samma joystick hålls under den uppmätta uppdateringen.

Detta är RAM-injicerade återspelningar av naturligt uppkomna snapshots, inte nya controller-only-reproduktioner av hela historien. Initiala emulatorprivata timer-/TIA-/stacktillstånd är inte identiska mellan emulatorerna. Samma definierade Frame-gräns och jämförda uppdatering används; bildruteförskjutningen från debuggerns första `frame` hanteras som i den accepterade adaptern.

Negativ B identifieras med SHA `04520f9f828b85b61349143b61891821e6cf00db77612d49080914154831abfb`, inte äldre missvisande B/D-filnamn. W012 B=263, D=262, B neutral=262 kvalificerar rasterobservatören. Neutrala naturkontroller är 262 men påstås inte ge samma RAM som aktiva indata.

Ett första kompletterande registerförsök med `runToPc` över bankbyte misslyckades trots grönt transportjobb. Sessionsdata underkändes av efterkontrollen. Stella-parserns implementation söker via disassembleringslistan; kontrollen ersattes med `stepWhile {(pc!=$f152)||(_bank!=#2)}`. De rättade sex sessionerna passerar PC-, bank-, pin- och RAM-kontroll. Försöket och lokala X11-fel bevaras som verktygsfel, inte ROM-fel. Ett initialt reset-test antog felaktigt återgång till meny; källan ResetGame och faktisk readback visar nytt spel med tre liv. Korrigerad kontroll accepterar denna befintliga regel.

## ROM och CPU-budget

|Bank|Funktion|Kod|Data|Explicit utfyllnad|ORG-luckor|Hotspots|Vektorer|Största lucka|
|---:|---|---:|---:|---:|---:|---:|---:|---:|
|0|Video A/B|1092|358|2446|190|4|6|109|
|1|D3-planerare, HUD, meny, musik|2468|908|3|707|4|6|107|
|2|Gameplay, kartor, FPrep, kollisionscache|2708|1176|42|160|4|6|63|
|3|Video C/D|1092|358|2446|190|4|6|109|
|Summa||7360|2800|4937|1247|16|24| |

Summan är exakt 16384. Utfyllnad är huvudsakligen placerings-/sprite-/sidstruktur och är inte automatiskt fri ROM. De 1247 ORG-bytena är fragmenterade. Bank 2 har bara 160 bytes luckor totalt och högst 63 sammanhängande. Ingen ny tilldelningsbar ROM eller RAM har tagits i anspråk; implementerad resursåtervinning är noll byte.

262×76 = 19912 CPU-cykler per reguljär NTSC-bildruta. VBLANK-timern laddas med 50 i bank 0/3 $F040, nominellt 3200 cykler. Efter HUD laddar bank 1 $F4D7 overscan med 38, nominellt 2432 cykler. Dessa är timerfönster, inte fritt användbara cykler. WSYNC, bankväxling, HUD och fasta epiloger ingår i den faktiska tidslinjen.

Relevanta kvarstående marginaler: villkorad start 1031/1088, reserv 57; villkorad fortsättning 952/960, reserv 8. Dessa är tidigare härledda villkorade gränser med giltiga skärmkoordinater. R466-17-3 +109, P7-near-399 +112 och naturlig Overscan +182 är fysisk marginal till den definierade frame-deadlinen, inte samma storhet som RIOT till noll. Naturlig WaitBlank 59 och tail 22 kvarstår. Ingen av dessa siffror ger universell WCET eller rätt att sänka trösklarna INTIM18/16. Ingen ändring rekommenderas i visible-kärnan; nedre PF2 c3 och GRP0 c6 samt 76-cykelgränsen bevaras.

## Stack och bankhantering

RIOT är 128 byte: $80–$F7 arbetsminne, 120 byte, och $F8–$FF reserverat stackområde, åtta byte. SP=$FF sätts i VideoReset. Åtta pushade byte innebär SP=$F7 men lägsta skrivna stackadress $F8; arbetsbyte $F7 skrivs först av en nionde push. SP och lägsta skrivna adress får inte blandas ihop.

Kontrollflödesanalysen följer faktiska assemblerade opkoder, båda grenutfallen, JSR-returadresser, RTS, PHA/PLA och alla direkta F6-hotspotväxlingar. Bankbyte lägger inte till en returadress och återställer inte automatiskt bank vid RTS. MusicBridge $FA90 och MusicReturn $FA96, FinalPlan/FPrep-gateways och HUD-returer modelleras därför på banknivå. Resetvektorer i alla banker går till $FF80 och bank 0. InitBank väljer bank 1; gameplay väljer bank 2; videoreturn väljer 0 eller 3. Fasta gateways ska inte flyttas en bank i taget.

Den konservativa övre gränsen är **åtta stackbyte** inom det analyserade normala kontrollflödet, jämfört med sex observerade i nya 208 och tidigare 1634 bildrutor. Maximalt abstrakt anropsförlopp omfattar Gameplay → F44ShotSubstep → ArcadeSound → MusicSetTone. Analysen ignorerar A-värdeskorrelationen som skiljer musik-tick från ljudhändelse och överskattar därför vissa kombinationer. Den ger ingen bevisad extra stackreserv utöver de reserverade åtta bytena. Ingen aktiv PHP/PLP/BRK/RTI finns; PHA/PLA används i poäng-/menyvägar och är balanserade. TXS finns bara i resetkopiorna.

Av 89 JSR-ställen når analysen 86. De tre övriga är bank 2:s oanvända InitGame-anrop, dess InitBank-kopia och FinalCarrierModulo:s FinalMod-anrop. Inga olösta direkta returer eller stackcykler hittades. De fyra indirekta hoppen i videobankerna använder DelayPtr. Alla assemblerade DelayN/DelayN_M-tabellmål överapproximeras. Gränsen gäller med källans giltiga delayindex, intakta returadresser och normala initierade speltillstånd; den är inte bevis mot godtycklig RAM-korruption eller debuggeromskriven kontrollkod. Hela arbetsminnets index-/fasinvarianter ingår inte i en formell maskinverifiering.

## RAM-livslängd och cache

RAM_MAP.md anger samtliga 120 adresser, överlagringar och fasägare. Viktiga gränser:

* D3 skriver renderköer och väljer kandidater i VBLANK. Candidates $EF–$F4 är döda innan samma fysiska bytes blir DelayQueue. QueueY+1 initieras även när första objekt saknas. Fyra aktörskandidater och nyckeln ger högst fem val; assist körs bara vid count 1–3 och lägger till högst ett. Sentinelindex är därför högst 5. QueueY[6]=$BA (RoomNumber), köernas BCD-bestsvansar $C8/$CF/$D6 och $F5:s AI-token ska inte skrivas som sjunde köpost.
* $95=NX[4] är renderhistorik LastDrawn, $9A=NY[4] rörelseflagga och $9F=NDir[4] projektilcache. Alla verkliga aktörsloopar begränsas till 0–3. InitRoom nollställer femte slotten. Menyn använder fem bytes $91–$95 och återgång initierar nytt rum innan gameplay.
* FPrep använder $8C–$8F, $D9, $DE, $ED/$EE och lämnar endast den färdiga $F5-token som senare NPC-uppdatering behöver. F466PreShot körs efter FPrep. Dess återanvändning av $DE/$ED/$EE sker efter dessa mellanvärdens sista läsning. Video skapar sina egna P0Setup/delay-värden innan användning; en äldre Tmp/AssistPtr-definition är inte ett samtidigt live-krav.
* $9F rensas vid varje pre-stage, även inaktiv projektil/avvisad budget, och vid InitRoom. Låga fem bitar är bästa träffkod, 31 betyder ingen träff; höga tre bitar anger kvarvarande aktörer. Noll innebär kall väg. Nyskjuten projektil får kall väg. Levande mål flyttas först efter projektiltestet; DeathTicks tar bort redan döende mål. Kalla, fulla och partiella vägar återanvänds från de riktade proven och tidigare semantiska cachepar.
* Gameplay nollställer $DB=MapSavedY innan projektillogiken. Den separata $9F-cachen kan sedan återställa bästa träff/kvarvarande antal. TX/TY anger senaste godkända väggcell; väggkontroll sker före accepterad aktörsträff. Därmed får target-cache inte gå förbi vägg. Retry/TryDir är faslokala räknare, inte persistent rendererdata.
* $DD är successivt Sound/scratch, P0InitialColor och RoomPFBase. Videon konsumerar P0-färg före omskrivning till PF-bas. Nästa gameplay/planering skriver sin ägares värde före läsning. $DF AudioTicks och $F6 musikalisk fas är däremot persistenta. $F7 EffectId läses endast av en kvarvarande, onådd gammal envelope-rutin; Music V4 använder event-ID i $DF:s höga nibble. Detta preciserar delleveransens alltför generella beskrivning av EffectId som live ljuddata. $F7 förblir på arbetsminnessidan; ingen ny fri-RAM-tilldelning görs.

Källgranskning och riktade körningar visar inget nytt read-before-write-, sentinel-, cacheinvaliderings- eller bankreturfel. Tidigare 101 cachepar, 36 väggfall, 524288 geometri-/kartmodellprov och en miljon pathmodellprov är återanvänd evidens, inte nya emulatorbildrutor. Ingen garanti för alla manipulerade initiala RAM-värden lämnas.

## Grafik, flimmer, gameplay och ljud

PACH VII:s bounded-arkiv återhämtades: SHA `9bab0e359abb4b3d7dc39681f268603f7cb9a97e34cf90cf7f2a58160684a426`. Yttre och samtliga inre ZIP-CRC kontrollerades. Faktiska JSON/JSONL, inte enbart rapporttext, granskades på nytt. Sparade utdrag omfattar båda Stella-kontrollsviter, events, behavior, edge och raster.

Återanvänd giltig evidens: 1776 rasterbildrutor över edge/death/broad, alla 262 och noll rapporterade extra/saknade spelar-, skott-, vägg-, vita/röda/guldfärgade pixlar; 96 nederkantsfixturer inklusive en avsiktligt särskild startup på 35 scanlines samt 26 naturliga nederkantsrutor utan pixelavvikelse. Fyra kartor täcker båda videobankerna. Dörrproven 320 RGB-rutor, poäng 64, kills 160, pickups 64, AI 32/880 tillfällen, död 648 rutor och samtidiga händelser 158 fall ligger kvar. Behavior har 256 rörelser, 64 neutrala, 48 väggfall, fyra resets och åtta riktningar/held-Fire/release. Dessa oförändrade domäner kördes inte en gång till för antalet provs skull.

Flimmer finns kvar: tidigare maxfrånvaro edge [8,11,11,3], broad [2,2,2,4]. Ingen nollflimmer- eller perfekt samtidighetspass utfärdas. AI och kollisioner förblir aktiva även när ett objekt inte visas en viss bildruta.

Ny ljudkontroll läser faktiska TIA AUDC/AUDF/AUDV för båda kanalerna. Event 0 startar med fyra ticks; event 1–6 med tolv. Registerföljderna matchar pitch/volymraderna: kill ändrar till AUDC0=14 i svansen, övriga nya ljud återställer AUDC0=12, effektvolymen blir noll efter countdown och baskanalens musik fortsätter enligt sin fas. Separat kontroll visar att skott inte avbryter pickup-cue, död preempterar pickup, StopAlarm nollställer musikalisk fas/kanal 1/eventräknare och nästa normala tick återupptar musiken. Game over mutar basen; FIRE restart och RESET återställer tre liv och aktivt rum.

Ljudproven ändrar A vid en verklig MusicBridge-call-frame och i ett alarmprov PC till faktiska StopAlarm. De kvalificerar subrutiner, registerordning och retur, inte naturlig uppkomst av varje händelsekombination. Den naturliga gameplayordningen stöds separat av de återlästa 158 events-proven. Ingen ändring av emuleringskärnan görs. Manuellt riktade tillstånd är uttryckligen diagnostik.

Tidigare giltig native TIA/PCM-evidens återanvänds: 300,373 s, 9452436 PCM-sampel vid 31469 Hz, noll klippning, PCM SHA `23f6a3e7e6fe38c976c92bcbb295c6e6be0570010787b0d255637d28061121e7`; 53 exits, 12 dödsfall, fyra gameovers/restarts i samma inspelning. Ingen ny femminutersinspelning eller subjektiv lyssningsbedömning påstås. Event 5 ligger tidigare med 56 cykler enligt tidigare evidens; ingen sampelidentisk ljudtiming garanteras.

## Reproducerbara byggen och källhygien

Använd officiell gemensam toolchain V1 och dess oförändrade native DASM. Den accepterade loggen innehåller faktisk SMOKE_PASS och ingår oförändrad. Det officiella X11-hjälpskriptet användes vid ett nytt lokalt bildskärmsproblem; lokal backend avvisades. Grafikdebuggerkontroller flyttades därför till fungerande Actions. Ny lokal X11-smoke hävdas inte. Den separata projektspecifika Gopher 0.57.2-pinnen är `801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da`; dess egen kvalificering och versionskontroll hålls skild från den gemensamma basens Gopher-version.

Kanonisk byggväg efter checkout av native commit:

```
python3 reproduce_f466d.py /path/to/let-me-out /path/to/approved/dasm /new/output
cd /new/output
sha256sum -c SHA256SUMS
```

Hjälpskriptet innehåller hela godkända flagglistan, kör build_finish.py från rätt katalog, kräver exakt D-hash och skriver relativa manifestnamn. repro1/repro2 i slutpaketet är nya native byggen; båda exakta. Kopia av repro1 flyttades innan manifestets 15 poster kontrollerades. Ursprungligt manifest med runner-absoluta sökvägar bevaras i accepterade paketet. Ingen historisk negativ evidens skrivs över.

Statisk kontroll pekar ut 292 onådda instruktionsbyte totalt (17/42/152/81 per bank) inom den modellerade kontrollgrafen. Detta är inte 292 byte godkänd fri ROM: mängden innehåller gatewayrester och resetkopior vars fasta adresser måste bevaras. Meningsfulla framtida kandidater i bank 2 är bl.a. TickAlarm 15 byte, gammal AudioEnvelope 19, ArcadeBCDSubtract 22 och FinalCarrierModulo 9. De får endast bli ett separat byteändrande förslag med adress-/tabell-/sidgranskning och riktade regressioner. Ingen sådan borttagning är implementerad eller rekommenderad före slutverifieringen.

Historiska byggflaggor och assembler-exkluderade experiment kostar inte ROM bara för att de finns i källträdet. Stora spriteutfyllnader får inte komprimeras utan nytt bevis för adressering och rasterkostnad. Kommentarer som "CapStart unused" och äldre ljudalias är underhållsproblem; de innebär inte visat runtimefel. Den nya RAM-kartan, kanoniska byggvägen och separeringen mellan fria luckor och layoututfyllnad är den genomförda dokumentationsstädningen.

## Slutlig rekommendation till MAIN XV

Ta emot **HEALTH_PASS_WITH_LIMITATIONS** för exakt fryst D och gå vidare till avgränsad, oberoende VERIFICATION. Ingen separat ROM-reparation motiveras av denna granskning. Prioritera återanvändbara 59/182/22-fixturer, riktade +109/+112-fall, kall/partiell cache, bankreturer samt stackgränsen. Lätta inte på stage-trösklar eller flytta beräkningar inför verifieringen.

Kvarstående begränsningar är den tunna villkorade åttacykelmarginalen, en konservativ stackgräns som fyller de åtta reserverade bytena, laglighetsantaganden för beräknade hopp och RAM-index, avsiktligt flimmer samt frånvaro av fysisk hårdvaru- och full mänsklig ljud-/spelbarhetsbedömning. Inget universellt bevis för alla spelhistorier krävs eller påstås. De är dokumenterade risker, inte nyreproducerade blockerare.

Status kvarstår: PRODUCT_APPROVAL_BLOCKED, G5_FORMAL_OPEN, INDEPENDENT_VERIFICATION=NOT_RUN, PHYSICAL_HARDWARE_UNVERIFIED. MAIN beslutar om mottagning och separat Verification.
