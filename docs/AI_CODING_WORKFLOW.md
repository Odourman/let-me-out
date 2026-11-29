# LET ME OUT! - AI-stött utvecklingsarbete (MAIN / ROM DEVELOPMENT / RESEARCH / VERIFICATION)

**Upprättad:** 2026-11-29. **Typ:** arbetsmetod, inte spelcanon, ny implementeringsauktorisation, ROM-testresultat eller ersättning för högre projektkällor.

## 1. Kort princip

Målet är en verklig spelbar och verifierbar Atari 2600-ROM. Optimera för **substantiella spelbara förbättringar per Codex-session**, inte maximal dokumentmängd eller många mikro-Issues.

**Arbetsflöde:** relevant källkontroll → kort teknisk plan → självständig implementation inom exakt delegerat scope → verklig DASM/build/emulatorkörning → separat MAIN-mottagning → oberoende Verification när den uttryckligen auktoriseras.

Repository, frysta ROM-bytes, originalbeslut och senare uttryckliga användarändringar är sakauktoritet. AI Memory, chatt, projektbilagor och daterade handoffs är inte det. Läs [aktuell projektstatus](CURRENT_AUTHORITY_STATUS_AND_WORK_QUEUE.md), [G5-beslutsgrind](gates/G5_AUTHORIZATION_BOUNDARY_AND_USER_CHOICE_2026-11-17.md), [AGENTS.md](../AGENTS.md), relevant Issue och fryst källkod. Kontrollera live innan du bygger vidare; daterade exempel är inte automatiskt aktuella.

## 2. Arbetsfördelning som sparar utvecklarkapacitet

- **MAIN:** kontrollera aktuella original och frysta checkpoints; välj högst prioriterade verkliga blockerare; formulera en kort arbetsorder och definiera skyddade krav, positiva/negativa regressioner, stoppsignal och leveransplats. MAIN:s källgranskning är inte emulatortest eller oberoende verifiering.
- **RESEARCH:** granska teknik, dokumentation, 30-tricks-arkivet och historiska negativa tester; ge källbelagda alternativ och realistiska begränsningar. Inga kodändringar eller självständigt implementationsmandat.
- **ROM DEVELOPMENT / Codex:** från exakt startcommit, skriv verklig 6507/DASM-assembler; bygg/kör/optimera/felsök iterativt och pröva flera tekniska angrepp inom uttryckligen delegerat scope. Inga återkommande användargodkännanden för varje tekniskt försök. Undvik långa statusmeddelanden och mikrorapporter när faktisk utveckling kan fortgå.
- **VERIFICATION:** oberoende granskning från originalkrav + startcommit + kandidatdiff/ROM, inte enbart utvecklarens motivering. Får inte automatiskt påbörjas eller tillskrivas MAIN/ROM DEVELOPMENT.
- **GRAPHICS och övriga specialister:** endast respektive godkända uppdrag.

## 3. Uppdrag till Codex: Goal + Context + Constraints + Done when

En effektiv order brukar rymmas i följande struktur:

```text
Goal: [en konkret spelbar eller teknisk förbättring]
Start: [exakt full commit; relevant fryst ROM/SHA; original- och Issue-länkar]
Scope: [berörda delsystem, teknisk frihet och vad som inte får ändras]
Observed defect: [verklig reproduktion och nuvarande utfall]
Done when: [exakta spelregler, bygg-, raster-, pixel-, RAM- och joystickkrav]
Regression: [kritiska positiva/negativa kontroller, inklusive kända FAIL]
Stop when: [konkret mål uppnått eller tydligt dokumenterad materiell blockerare]
Deliver: [fryst commit, reproduktionskommandon, ROM, SHA256, riktiga råloggar, bilder/klipp, tydligt PASS/FAIL/NOT_RUN, Issue-plats]
```

Ge agenten **bara relevanta** källor och hänvisa till omfattande historik i stället för att klistra in den. `AGENTS.md` ska fungera som karta med bestående regler, inte som ett ständigt växande uppslagsverk. Välj kort, verifierad kontext före maximal kontext. Avlasta inte verklig felsökning genom att dölja nödvändig information.

## 4. Prioritera maskinella kontroller

Där de kan automatiseras bör verifierbara regler vara tester/CI snarare än enbart textinstruktioner:

- Verifiera assembler-/emulatorversioner, repository, branch, låsta bas-commits och exact build flags i preflight.
- Kontrollera F6-ROM 16 384 byte, hash, DASM exit/warnings, reproducible binary, bank boundaries.
- Mät NTSC 262 scanlines/bild, högst 76 CPU-cykler/scanline och totalt RIOT 128 byte **inklusive stack**; mät värsta faktiskt körda väg.
- Jämför spritebilder pixel för pixel med *rättvända* frysta 8x9-originalmasker; skilj logiska X/Y från verkliga pixelpositioner.
- Kontrollera riktig joystick-kallstart, nyckelfall/upptagning under PÅ/AV, skott, poäng/liv, låst/öppen dörr och fysisk utgång.
- Spara tidiga/omogna negativa rasterprober och kontrollera att nya positiva testfall inte blir inaktuella/syntetiskt omöjliga.
- Fullständiga emulatorloggar sparas som artefakt; rapportera endast koncisa mätresultat och relevanta felrader i chatten.

En SHA256-match är **filintegritet**, inte emulator-PASS. `SOURCE_ONLY`, `SYNTHETIC`, `DEVELOPER_OBSERVED`, `MAIN_REVIEWED` och `INDEPENDENT_VERIFICATION` ska hållas isär. En verklig emulatorbild är starkare än en beräknad spriteplan, men inte samma sak som fysisk konsoltestning.

## 5. Erfarenheter att inte upprepa

- F6-bankbyte ger fler kod-/databyte, **inte** fler TIA-players, RIOT-byte eller CPU-cykler på aktiv rasterrad.
- P0/P1, GRP, RESP, NUSIZ, VDEL, HMOVE, COLUP0/1 och PF delar ofta samma knappa rasterbudget; mät hela objektkonflikten (NPC + P0 + M0 + key + vägg) innan en specialprobe generaliseras.
- Fem fiender på samma Y och den gula nyckeln i spelarens band är *separata* tekniska blockerare; delvisa diagnospass löser inte ett helt spel.
- Exempel på tidigare falsk trygghet: vertikalt felvända sprites som autoklassats som PASS; olika statiska ROM-fall som felaktigt beskrivits som runtime fri X/Y; syntetiska key+fem-alive-tillstånd som inte motsvarar verkliga spelregler; fel TV-aperture vid screenshot-tolkning; 76-cykelschema där en enda extra INY ger 263 scanlines.
- Skilj verktygs-/debuggertransportproblem från spelkodens faktiska blockerare. Gör en kort miljöpreflight och återanvänd väl fungerande verktyg.

För full teknikbakgrund: [exakt 30 Atari-trick](RESEARCH_30_ORIGINAL_ATARI_TRICKS_2026-11-16.md), [30-tricks-kombinationer](MAIN_VI_30_TRICKS_CROSS_OBJECT_REASSESSMENT_2026-11-17.md), [negativa tester](gates/G2_NEGATIVE_TESTS_AND_NONREPEAT_RULES_2026-11-17.md) och [resurskontrakt](gates/G3_RESOURCE_CONTRACT_COMPLETION_RECEIPT_2026-11-17.md).

## 6. Behörighet och kontinuitet

LM-D29 och LM-D30 tillåter fortlöpande avgränsade tekniska tester och flera rimliga metoder utan nytt personligt godkännande per försök, men **inte** tyst ny V03/G6/F12, fyrarumsproduktionscutover, förändrade masker/AI/antal/regler, PAL/mapper, PR-merge, release eller självständig oberoende Verification. En Issue-kommentar startar inte separat Codex.

**När utveckling återupptas:** hämta aktuell Issue/status igen, bekräfta exakt fryst start och återanvänd testkedjan. Skicka *en* kort sammanhängande uppdragsbeskrivning till rätt separat ROM DEVELOPMENT-chatt. Flera sessioner eller lägre/högre reasoning väljs utifrån uppgiftens svårighet, inte efter ett obevisat generellt kostnadslöfte.
