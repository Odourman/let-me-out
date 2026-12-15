# LET ME OUT! — FINAL HEALTH I, samlad fortsatt revision

2026-12-15. HEALTH → MAIN XX. **FINAL_HEALTH_HOLD / AUDIT_INCOMPLETE / NO_NEW_CONFIRMED_PRODUCT_DEFECT / FREEZE_DUAL2 / RETAIN_1_0 / NO_PROMOTION.** HOLD gäller granskningens täckning, inte ett bevisat fel i spelet. Den tidigare delrapporten bevaras. HEALTH är inte oberoende VERIFICATION.

Den här fortsättningen löste smoke-blockeraren och genomförde betydligt fler faktiska tester. Den har **inte** slutfört hela originalorderns fullständiga käll-, RAM-, timing-, kollisions- och långtidsrevision. Ingen ovillkorlig slutsats om frånvaro av buggar eller teknisk lämplighet för slutpaketering är befogad. Ingen produktändring eller ny kandidat har skapats.

## Identitet och beslut

* Revisionsobjekt: fryst Git-commit `7d1767db256afd6e3342e8d4126601a4c188d16d`, F6 NTSC 16384 byte, SHA256 `34af246f12042807bc3ebc82d20a3e0a2751a081b12f0d242c1df6b70f5fc64b`. Godkännande av spelets upplevelse är användarrapporterat; faktisk spelplattform och hash på den provspelade kopian är inte verifierade.
* Kontroll: RC2 commit `9074f9e81d8625890ae10ee78f0d5ce0baca6c7e`, SHA256 `0f9a522ae3d6afbd1b65cf41cf29e395a7a3c165777fcd1285ce711c8eedfd23`. RC2 är fortsatt officiell 1.0 tills separat beslut fattas.
* Två rena Dual2-byggen och kontrollbygget är byteidentiska med respektive hämtad ROM; Dual2 feature-off matchar RC2. Det återhämtade bygget och byggen på Actions matchar också. Se tidigare delrapport och nya loggar. CLEANUP-experimentet nedan är en isolerad kopia.

## Verktyg och miljö

**PASS — ny faktisk SMOKE_PASS**, GitHub Actions [49403740908](https://github.com/Odourman/let-me-out/actions/runs/49403740908). Oförändrad officiell X11-hjälpare SHA256 `9f9ea24ba4455e2def84802a656775fabded7c90c19975fad296593804427c37`, officiell kit-ZIP SHA `b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b` och inre manifest verifierades. Den samma officiella ZIP:en återfanns i en existerande projektrelaterad Actions-artefakt. Runnern använde Xvfb/xauth och den installerade ImageMagick 6 genom en hostadapter som hjälpskriptet själv kvalificerade. Originalets script och kit ändrades inte. Smoke omfattade DASM, Gopher-regression och Stella med FIRE-bildkontroll. Även Actions 49404030995 och 49453189033 körde smoke framgångsrikt.

Lokal Xvfb återställdes men X-servern kunde inte skapa Unix-socket i den lokala miljön. Det är en värdmiljöbegränsning, inte ett produktfel. Tidiga misslyckanden och senare försök har bevarats. Stock Gopher 0.57.2, revision `2af86eb725739adbf3d9d45cea2ed69eea57da2a`, binär SHA `801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da`, återställdes från tidigare kvalificerad artefakt. Kitets Gopher 0.55.0 är en annan version. Stella 6.7.1 kommer från det verifierade kitet. Py65 1.2.0 används endast för modellkörningar.

Automatisk arbetsytestädning raderade tillfälliga lokala filer under arbetet. GitHub Actions och tidigare Drive-paket överlevde. De viktigaste lokala spel-, poäng-, grafik- och modellkontrollerna återskapades; påståenden nedan baseras på de nya sparade råloggarna. Inga förlorade osparade tester räknas som bevis.

## Täckningsmatris

| Område | Status | Faktisk kontroll och gräns |
|---|---|---|
| Identitet, bygg, mapper | PASS för identitet | Twins, RC2, feature-off och ny Actions-build matchar. Gopher rapporterar F6; Stella kördes med F6 explicit valt. |
| ROM/banker | PARTIAL | Listingsbaserad inventering och vektorer lästa, men inte komplett bevis av alla indirekta referenser eller säkert återanvändbart utrymme. |
| Källkod/RAM | PARTIAL | Relevanta poäng-, PRNG-, initierings-, kart- och timingvägar granskade, inte varje aktiv subrutin eller samtliga variablers livstid. |
| Stack | PARTIAL | Tidigare statisk modell max 6 byte under giltiga tillstånd. 100 nya förberedda fall, fyra avläsningspunkter vardera, minsta observerade SP `$fd`. Inte kontinuerlig maxdjupsmätning. |
| Timing/raster | PARTIAL | 200 nya snapshot-fixtures med 262 raster och ingen underflow i avlästa timerpunkter; längre controllerhistorier nedan. Inte full kernel- eller nåbarhetsbevis. |
| Rörelse/kollision | PARTIAL | Två 1200-frame bildreplayer, 870 observerade androidrörelser granskade mot en separat 8x9-vägg/peer-modell; inga modellvittnen. Inte alla spelare/skott/hörn/samtidiga händelser. |
| Kartor/nyckel/dörr | PARTIAL | Fyra kartmodeller sammanhängande; faktiska exits och pickups förekommer i spel. Inte komplett native bevis för alla möjliga key-drop-positioner. |
| Poäng/liv/BEST | PARTIAL | 128 riktade syntetiska native-händelser samt uttömmande instruktionsemulering och livsgränsmodell. Inte alla native kombinationer, rollback och exploateringar. |
| PRNG/spawn | PARTIAL | Alla 65536 PRNG-tillstånd i käll- och opkodsförankrad modell; inte full faktisk rumsstartsdistribution eller alla spawnkombinationer. |
| Grafik/HUD | PARTIAL | Två färska 1200-frame bildreplayer och 662 HUD-pixelkontroller; ingen komplett synlighetsgaranti eller full pixelrevision. |
| Ljud | PARTIAL | 236 förberedda registerfall lika RC2/off; ett 15 s separat autentiskt Gopher-PCM-prov på syntetiska kontroller. Ingen full händelsebaserad PCM-differens. |
| Input/reset/Game Over | PARTIAL | Controllerhistorier innehåller naturliga dödsfall och omstarter. Alla konsolswitchar och resetlägen är inte testade. |
| Långtid | PARTIAL | Två 4005/4006-frame policykörningar med verklig progression samt 3×2400 andra inputmönster. Långt under en miljon; storleksmålet ger ingen garanti. |
| Stella/RetroN/originalhårdvara | PARTIAL / NOT_RUN / NOT_RUN | Stella 6.7.1 startade spelet och fångade bild efter skickade input; RetroN 77 och original-TIA/6507 testades inte i denna revision. |
| Död kod/städning/research | PARTIAL | Byteidentisk källstädning demonstrerad, men inte komplett dödkodsbevis eller genomgång av alla 30 trick. |

## Nya native-resultat

Två controllerstyrda Gopher-körningar: **4005 respektive 4006 frames**, varav en uppstartsframe vardera hade 35 linjer och **4004 respektive 4005 reguljära frames hade 262 linjer**. De besökte samtliga fyra rum och hade vardera åtta faktiska exits. Respektive logg registrerar 6/5 dödsfall och 2/1 omstarter. Policy och ramdata är inte en mänsklig synmodell. Två ytterligare Actions-körningar hade vardera 1604 frames, 1603 reguljära 262-linjersframes, tre exits och två dödsfall. Trots olika slumpfrön gav de samma redovisade historik; räkna dem inte som oberoende variation.

Tre andra controllersekvenser, passiv, hållen FIRE och slumpmässig, gav vardera 2399 reguljära 262-linjersframes plus en uppstartsframe. Passivt spel gav inga observerade exits; mängden inaktivitet är inte progressionstäckning. Räknarna i dessa sekvenser är enkla tillståndsövergångar, inte fullständiga orakel för händelser eller exploateringar.

En tredje 700-frame genomspelning med autentiska Gopher-bilder gav 699 reguljära 262-linjersframes, en exit och 662 aktiva HUD-pixelkontroller utan orakelfel. Tillhörande video saknar ljud. En separat Stella-bild från [Actions 49453189033](https://github.com/Odourman/let-me-out/actions/runs/49453189033) visar spelare och fyra vita androider efter att FIRE och höger skickats. Det bevisar inte objektiv färg-, timing- eller komplett controllerparitet mellan emulatorer.

Två oberoende nyss dragna uppsättningar om 100 snapshots från Gopher-replayer återställdes som **syntetiska fixtures**. Alla 200 uppmätta frames hade 262 linjer och ingen timerflagga i de avlästa punkterna var underflödig. Första uppsättningen: minsta observerade tid till WaitBlank-underflow 503 CPU-cykler och minsta fysiska overscanmarginal 643 cykler enligt det använda instrumentet. Andra: motsvarande 351 och 684 cykler; SP minst `$fd` vid de fyra kontrollpunkterna. Dessa urval är inte värsta-fall-bevis och är inte direkt jämförbara med villkorade 7-cykelsmodellen.

128 förberedda native-poängfall, 16 startpoäng × kill/pickup × fyra rum, klarade per-event -60 med nollgolv respektive +120 med tak, inklusive 0, 59, 60, 499, 500 och 65535. Faktisk händelse och 262 raster kontrollerades. Dessa POKE-förberedda tillstånd är inte naturliga spelbanor; exit, commit, BEST, samtidiga händelser och alla extralivsgränser ingår inte i denna native-serie.

## Grafik, flimmer och rörelse

Två 1200-frame controllerreplayer producerade faktiska Gopher-PNG:er, där 1199/1200 var reguljära 262-linjersframes per replay. Replayhistorierna innehåller pins men inte ursprungliga RAM-snapshots. Rapportfältet `history_state_divergences: 0` betyder därför **inte** att samma speltillstånd som i den ursprungliga banan verifierats. Resultaten gäller de nya replayerna.

Replay 1: 36 registrerade frånvarotillfällen, högst 1 sammanhängande frame; 0 frånvaro av 215 exponeringar inom Chebyshev-avstånd 16. Replay 2: 42 frånvarotillfällen, högst 2 sammanhängande frames; 3 frånvaro av 65 näraexponeringar, högst 2 i följd. Inga partiella masker klassificerades i dessa urval; överlapp har egna kategorier. Dessa frekvenser är inte matchade positioner eller populationsskattningar. Tidigare oberoende historik med upp till fyra frånvarande frames och kort rörelsepaus kvarstår som KNOWN LIMITATION, inte nytt fel eller retroaktivt bortförklarad evidens.

En geometrihärledd analys av samma sparade RAM-före/efter-snapshots fann inga kandidatvittnen på väggpenetration, diagonal androidförflyttning > en axel, steg över fyra pixlar eller androidöverlapp vid 460 + 410 observerade förflyttningar inom samma aktiva scen. Detta är begränsad native observation med separat modell, inte uttömmande kollisionsbevis. Samtliga fyra 8x9-kartmodeller med stängd dörr hade en sammanhängande fri komponent och laglig spelspawn, men faktisk nyckelnåbarhet påverkas även av ROM-logik och dynamiska aktörer.

## Poäng, liv och slump — modellresultat

Py65 körde de faktiska bank-2-instruktionerna för `SFAdd120` `$f2ea`, `F47KillPreview` `$faad` och `F47Commit` `$f96e` för alla 65536 ingångspoäng: **196608 syntetiska rutinanrop, 0 differenser** mot referens för +120, -60 med nollgolv och decimal-till-binär commit. En ytterligare modell körde faktisk `ArcadeLifeCheck` `$f9a8` med tre representativa tidigare grindvärden per poäng: **196608 fall, 0 differenser** mot `floor(score/500)` och permanent maxgrind. Sound-anropet stoppades vid ingång. Dessa är MODEL_ONLY: ingen Atari-buss, verklig händelseordning, timing eller alla grindkombinationer testades.

PRNG-modellen verifierade aktuell ROM-opkodsekvens: noll är ett låst tillstånd, medan alla 65535 övriga tillstånd bildar en cykel. Av 64512 accepterade icke-nolltillstånd ger varje kombination av bärarens två bitar och lågbyte 63 förekomster. 256 värden på initial INTIM ger 255 distinkta starttillstånd i modellen, samtliga icke-noll. Det är en cykelegenskap, inte bevis för faktisk rumsstartsfördelning eller oberoende över tid.

## Ljud

236 förberedda event- och överlappfall kördes i stock Gopher mot Dual2 och byteidentisk RC2-feature-off; hela de sparade 236/236 posterna, inklusive ljudregister och 262 raster, var lika. Detta är syntetiska föregångartillstånd, inte en full PCM-jämförelse. Separat [Actions 49452195763](https://github.com/Odourman/let-me-out/actions/runs/49452195763) gav 15,023 s faktisk Gopher-PCM, mono 31360 Hz, SHA256 `dcbda43878e4cea2e64f119095f828512f793fa27f9478a285a1aeb4f08dc187`, peak -13,53 dBFS och RMS -29,10 dBFS, från en syntetisk controllersekvens. Detta är en separat replay, inte ljud synkroniserat med gameplayvideon. Efter WAV-skapandet saknades ffprobe på runnern; provet kontrollerades lokalt efteråt. En tidigare Xvfb-krasch är ett bevarat verktygsnegativt fall.

## ROM, reset och städning

Listingsinventering per bank: video/room-video vardera 1223 kodbyte, 402 databyte, 2446 explicit fill och 15 ORG-gap; logic 2756 kod, 1118 data, 7 fill, 205 gap; map-service 3037 kod, 1002 data, 17 fill, 30 gap. Varje bank har fyra hotspots och sex vektorbyte. Detta är allokering, **inte** ett mått på säkert ledigt utrymme. Samtliga bankvektorer pekar på `$ff80`; reset skriver F6-bankhotspot `$fff6`, och bank 0 fortsätter till VideoReset. Källan visar en kallstartsslinga som skriver noll till `$80..$ff`; detta är SOURCE_ONLY, inte uttömmande dynamiskt RAM-test.

Isolerad borttagning av en kommentar i `final_rules.inc` gav byteidentisk Dual2-ROM. Det demonstrerar kategori A på källnivå men kommentaren är användbar: **ändringen rekommenderas inte**, eftersom den inte förbättrar spelet. Ingen aktiv kod eller tabell har bevisats onödig och värd att ta bort. Potentiellt ROM-ändrande städning utan påvisad nytta rekommenderas inte. Historiska experiment och negativa bevis ska bevaras.

## Fynd och begränsningar

* **HEALTH-KNOWN-01, KNOWN LIMITATION:** tidigare dokumenterade korta budgetavslag och flimmer, inklusive max fyra frånvarande frames i äldre historik. Nya urval ändrar inte den tidigare observationen.
* **HEALTH-RISK-01, UNPROVEN RISK:** den villkorade 7/6-cykelsmarginalen bygger på angivna giltighets- och timingantaganden. Ingen ny faktisk överträdelse har påvisats, men hela spelets alla nåbara vägar och originalhårdvara är inte bevisade.
* **HEALTH-ENV-01, ENVIRONMENT / RESOLVED FOR RUNNER:** lokal Unix-socket spärrad; Actions gav faktisk smoke. Värdproblem är inte ROM-defekt.
* **HEALTH-DATA-01, EVIDENCE LIMIT:** temporär arbetsytestädning raderade osparade lokala loggar; relevanta kontroller återkördes och verifierade paket sparades. Inga förlorade testresultat används som råbevis.

Ingen ny reproducerad P0/P1/P2-produktbugg eller bevisad exploatering har identifierats i dessa begränsade tester. Det besvarar **inte** frågan om oupptäckta kritiska fel, längre låsningar, alla score-exploateringar, alla RAM-konflikter, fullständigt TIA/PCM-beteende eller full tidssäkerhet existerar. De är otillräckligt undersökta. Ingen ny programmering rekommenderas utan konkret reproducerat och proportionerligt viktigt fynd.

## RetroN 77 — kort manuellt test vid behov

Användarens acceptans ska inte göras om i onödan. Om exakt plattform och kopia ännu inte är dokumenterade: notera RetroN-firmware/version, kontrollera filens SHA256 före överföring och starta exakt Dual2. Prova kort start, rörelse/skott, nyckel + fysisk exit, död/omstart, bild och ljud samt om kvarvarande kort flimmer känns acceptabelt. Notera en konkret avvikelse och scenario om något går fel. Ändra inte firmware bara för detta test.

RetroN 77 är en konsol som kör Stella, och den ursprungliga firmware-grenen beskrivs av Stella-projektet som baserad på 3.7.5 medan community-firmware använder senare Stella; användarens version är okänd. Källor: [Stella RetroN 77 wiki](https://github.com/stella-emu/stella/wiki/Retron-77), [Hyperkin firmware-sida](https://wholesale.hyperkin.com/pages/retron-77-firmware). RetroN-resultat är inte observation på original-TIA/6507. Originalhårdvara **NOT_RUN**.

## Evidens och nästa beslut

En komplett indexerad fortsättningssamling med nya råloggar, scripts, PNG, ljud, modellresultat, build-/smoke-artefakter och SHA256-manifest levereras separat. Tidigare delrapport och dess Drive-arkiv behålls. De enskilda komponenterna är uppladdade i projektmappen och återhämtade/hashverifierade där detta anges i evidensindex. MAIN ska granska sakligt; därefter krävs att kvarstående luckor täcks eller uttryckligen accepteras inom korrekt beslutsordning. Ingen release, ersättning av RC2 eller oberoende verifiering är utförd. STOP → MAIN XX.
