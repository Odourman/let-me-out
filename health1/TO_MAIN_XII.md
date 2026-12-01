# HEALTH I -> MAIN XII, 2026-12-01

**HEALTH_PARTIAL / HEALTH_LAB_MEASURED_IMPROVEMENT / HEALTH_REPRODUCED_CRITICAL_FAILURE.**
**EXPERIMENT_ONLY / NO_PROMOTION / G5_FORMAL_OPEN / INDEPENDENT_VERIFICATION=NOT_RUN.**

## Resultat
Primär bas: 94da4f89fce0a7254272da9bc6b4fa717604aebb. Separat recoverygren; main och ROM DEVELOPMENT-grenen lämnas orörda.

Fyra opt-in förbättringar har byggts och mätts lokalt:
1. FinishHorizontal ersätter en hel blank WSYNC efter HMOVE med en 24-cyklers väntan före HMCLR. Aktiv M0-positionering orsakade sen BlankWait och 16x263 i evasive seed403 ruta308–323. Detta vittne blir 337/337 giltiga262-radersrutor (24–360).
2. HitBox testar samma sex kollisionspunkter som tre OR-par över angränsande kartbytesrader. Alla262144 byte-XY/kartfall har samma carryresultat; max392->220 CPU-cykler. Vissa tidiga avvisningar blir upp till17 cykler långsammare.
3. Carrier modulo5 med villkorliga multiplar160/80/40/20/10/5: max270->44 cykler, alla256 inputvärden samma svar.
4. Spawn modulo7 med224/112/56/28/14/7:38–43 cykler, alla256 inputvärden samma A/Y. Ingen ändrad slumpdragssekvens.

Observerad stack på samma naturliga A–D-input:8->6byte (1155 TOP+906 BOTTOM-rutor). Detta är inte global stackgaranti eller rätt att återanvända F8/F9. Ingen ny RIOT-allokering. Kostnad107 ytterligare bank2-ORG-byte; verklig gap904/900->797/793, ingen ROM-besparing.

## Experiment-ROM
F6/NTSC,16384byte:
- TOP 38a11144c5dcccc2630e76fe2b6865db8fd570cab9122f3eb4afe4370ea95278
- BOTTOM 56f7c760b342968c26e9b0d2d2b037d06d6e85f193599adfed3a0958bd95691c

Standardbyggen utan HEALTH-flaggorna är oförändrade. Native basbyggen matchade uppdraget två gånger/kant. General och fyrarumsrollback har också byggts om byteidentiskt.

## Verkliga begränsningar
Längre stress är fortfarande FAIL: TOP ruta4124=263 (sen VBLANK/BlankWait SL39 med key+shot), BOTTOM1751=263 (sen overscan/Touch/InitRoom). Körningarna stoppades vid första fel;10000 var mål, inte uppnådd PASS-kvot. Tidigare mellanvariant gav BOTTOM289rader. TIMINT/INTIM-wrap och fulla framebudgetar är fortfarande öppna.

Renderercoverage är oförändrad:890/2400 kompletta masker;15/480 fall med fem fulla,3810 extra vita,529 extra gula,4846 saknade bruna pixlar. Patient-input visar upp till140 helt frånvarande rutor för en levande NPC. Ingen flimmerwaiver eller global fysisk omöjlighet följer.

Båda kanter lokalt:60/60 riktade femmaskfall,168/168 trippelfall med minst fyra hela masker,240 coveragefall,7 HUD-fixturer,4 startbanker och faktisk adaptiv controller A->B->C->D med195/375/555/735 poäng och3/3/4/4liv. Inga POKE i de naturliga controllersekvenserna; coverage och HUD är märkta fixturer.

Färska A/A:337 lika tillstånd och framebuffer. A/B:48 semantiska RAM-byte lika i337rutor;321 tidigare giltiga bilder identiska; endast16 gamla ogiltiga bilder ändras och korrigeras. Full scratch/PCM-paritet är inte bevisad.

Faktisk 6502-emulering av Random/InitForms/carrier ger period65535,61440 accepterade tillstånd och5120 gemensamma form/bärarutfall exakt12gånger. Ingen fysisk seed-/slumpgaranti. Scoregränsfixtur:65535+15 ger binärt14 medan BCD65550; overflow-policy ej vald. Sju ljudeffekter släcker volym efter sina ticks i CPU-test, men rå PCM och lyssning NOT_RUN. Stock Stella6.7.1 dummy-frontend gav svart PNG/bounds-fel; ingen giltig Stella-kors-PASS.

## Integritet och källhälsa
Officiellt Drive-arkiv dynamic:52284790byte/9569poster, CRC utan fel, själv omhashat till78cece47a21f8e4b4e004cb3bfbebc2f48d681a288accc86edb425fc108403b0. Alla29 ändrade källfiler matchade Git-blobs. Originalhandoff:20/20manifest och semantiskt identiska originalmasker.

Main-status börjar fortfarande med general/ad85 trots den senare dynamic-leveransen. Daterade branchdokument är inte aktuell auktoritet. Senare användarbeslut om fem/randomformer/-30/brun negativ dörr/gul blinknyckel gäller inom sina områden. Ursprunglig spelare/skott är8-riktad;4riktningar avser NPC. Inga kreativa ändringar gjorda.

Arbetsmiljön kopplades bort under paketeringen innan lokal commit9aabfff eller råarkivet hann publiceras. De ursprungliga råfilerna är därför inte tillgängliga från den lokala leveransen. Recoverygrenen återskapar koden; CI kontrollerar uttryckligen de redan uppmätta ROM-hasharna och återskapar native råbevis. Återställningskörning 46618096444 är nu faktiskt avslutad: 2/2 matrixjobb SUCCESS. Native bas/kandidat-hashar, 60 femmaskfall/kant, 168 trippelfall/kant, 480 matched coveragefall, 14 HUD-fixturer, åtta bankstarter, båda naturliga A–D-rutter, baseline/kandidat-stack, CPU-exhaustion och båda längre negativa stressvittnena är omkörda. TOP A/A/A/B är också omkörd. SUCCESS betyder att de avgränsade Health-assertionerna, inklusive förväntade FAIL-vittnen, fungerar; det betyder fortfarande LONG_STRESS_FAIL för spelet.

## Rekommendation
Granska isolerade optimeringar som integrationskandidater. Behåll fullgame/raster-FAIL öppna. Stäng VBLANK-plannerbudget och overscan/InitRoom/RNG-rejection på sparade stressvittnen, därefter full Stella/RAM/PCM och global bankad stack/liveness. MAIN beslutar integration; ingen merge, release eller oberoende självverifiering.

## Fryst publicerad leverans

Assembler/source commit: 37cb8dcdef9e1a6af9549753abae711437be6991. CI-harnessfix: beba46ea33518bcaa661f8574fa92a648ad458c2; endast inventory valde tidigare fel .bin när bas och kandidat fanns tillsammans. Första körningen46617819494 behålls som negativ verktygsevidens. Den korrekta körningen är https://github.com/Odourman/let-me-out/actions/runs/46618096444 .

ROM-bytena har återskapats i separat native bygge46618319203, hashkontrollerats, sparats i Git och återlästs byteidentiskt via anslutningen. De finns permanent under health1/rom/. Sammanfattningar och artefaktmanifest finns i CI_VERIFIED_SUMMARY.json. Nya råarkiv: TOP16682832byte SHA256 c12305e26c34bc373d3ea889c2765f4ebf26db01d6e2b121fc010d03b897ebe6; BOTTOM12242441byte SHA256 37f303407489654f4c91232009b7c137192c0273e9090080d76fd3f191d23e73. GitHub-artefakterna lagras till2027-03-01. Källor, ROM och denna sammanfattning är permanent Git-historik.

Driveuppladdning av råarkiv/rapporter blockerades av primärmiljöns bortkoppling. Den skapade nya Drive-mappen är inte en full leverans; använd GitHub-källorna och Actions-artefakterna. En ny körmiljö behövs för eventuell senare byteuppladdning till Drive. Ingen automatisk fortsatt bakgrundskörning eller produktionsintegration pågår.
