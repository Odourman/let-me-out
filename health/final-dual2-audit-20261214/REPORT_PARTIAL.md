# LET ME OUT! FINAL HEALTH I – ofullständig kontrollpunkt

2026-12-14. HEALTH → MAIN XX. Disposition: **FINAL_HEALTH_HOLD** på grund av otillräcklig granskning, inte ett konstaterat produktfel. Detta är inte independent verification och inte en rekommendation om ändring, promotion eller release. Dual2 och RC2 är oförändrade.

## Auktoritet och identitet

Den levande arbetskön och Issue #31:s order 7714723281 har kontrollerats. Den anger uttrycklig användarrapporterad gameplayacceptans, men inte verifierad plattform, firmware eller hash på den testade kopian. Original-Atari är NOT_RUN. RC2 är fortsatt officiell 1.0; Dual2 är fryst utan promotion. Ordens underliggande originalbeslut och alla tidigare rapporter har inte granskats fullständigt.

Hämtade Drive-ROM: Dual2 16384 byte SHA256 `34af246f12042807bc3ebc82d20a3e0a2751a081b12f0d242c1df6b70f5fc64b`; RC2 16384 byte SHA256 `0f9a522ae3d6afbd1b65cf41cf29e395a7a3c165777fcd1285ce711c8eedfd23`.

## Utfört

* PASS, BUILD_OBSERVED: separata rena Git-arkiv från Dual2 commit `7d1767db256afd6e3342e8d4126601a4c188d16d` byggdes två gånger med gemensamma kitets DASM och tidigare verifierings build-xv.sh/env.sh, `LMO_SCOREFLOOR=1 LMO_EMERGENCY=1`. Båda fick exakt Dual2-hash. Separat arkiv från RC2 commit `9074f9e81d8625890ae10ee78f0d5ce0baca6c7e`, med `LMO_EMERGENCY=0`, fick RC2-hash. Dual2 feature-off fick också RC2-hash. Byggloggar och exakta flaggor i build-xv.sh från tidigare evidensarkiv. Dessa bevisar byteidentitet, inte gameplaykorrekthet.
* PASS, TOOLCHAIN INTEGRITY: Drive-kit-ZIP SHA256 `b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b`, inre tar-fil och kitets SHA256SUMS kontrollerade. Paketets VERSIONS anger DASM 2.20.14.1, Stella 6.7.1, Gopher 0.55.0. Detta är inte den separat kvalificerade Gopher 0.57.2.
* PARTIAL, NATIVE_EMULATOR_OBSERVED: Gopher 0.55.0 headless regress add och regress run 1800 frames gav 1 success, 0 fail. Automatisk baslinje och replay använder samma ROM; utan inputstrategi eller tillståndstäckning är det inte gameplay- eller timinggodkännande.
* PARTIAL, MODEL_ONLY: tidigare oberoende `audit_dual_budget.py` kördes mot nytt Dual2-bygge: alla 12 klasser, 76 WSYNC-faser i modellen, minsta villkorade marginal 7 cykler, 6 med extra avdrag. Modellen är återanvänd och omfattar inte universellt alla nåbara tillstånd, hela kernelns rastervägar eller silikon.
* PARTIAL, MODEL_ONLY: tidigare `static_stack_refined.py` kördes mot nytt bygge, 8239 matchade instruktionsbytes, 6231 CFG-tillstånd, 94/97 JSR-platser, giltiga tillstånd och modellantaganden ger maximalt 6 stackbytes, SP minst F9. Inte dynamisk stackmätning eller full RAM-livstidsanalys.
* PARTIAL, MODEL_ONLY: tidigare `audit_mod_geometry.py` återkörd med B-geometri aktiverad: 256/256 moduloekvivalens och 0 avvikelser i 88160 kontrollerade geometriankare. Det bevisar inte alla nyckelpositioners nåbarhet eller gameplay. En första körning utan `LMO_B_GEOMETRY=1` gav AssertionError, en felkonfigurerad modellkörning, inte ett bevisat ROM-fel. Efter att projektets env.sh laddats passerade modellen.
* PRIOR_INDEPENDENT_VERIFICATION: tidigare rapport 12aa0f12 anger begränsad risk-PASS, 598/600 fria vertikala möjligheter, två nekade uppdateringar och återhämtning efter cirka 0,167 s samt historiskt max fyra frånvarande frames. Detta är äldre verifieringsresultat, inte nytt HEALTH-bevis eller universell garanti. Near-player-populationerna kan inte jämföras som identiska.

## Blockerare och täckning

Obligatorisk ny SMOKE_PASS: **NOT_RUN/FAILED TO START**. Den officiella X11-hjälparen avbröts vid `command -v xvfb-run`; både xvfb-run och Xvfb saknas. Ingen separat godkänd installation lyckades genomföras i denna körning. Bygg och headless replay ersätter inte smoke. Stella gameplay, skärmdumpar, ljud/PCM och Gopher 0.57.2: NOT_RUN. Rapporten innehåller inga nya tester på originalhårdvara eller RetroN.

Hela källkoden, återstående timingvägar, dynamisk RAM/stack, rörelse, kollisioner, nyckelåtkomst, poäng/liv/BEST/exploateringar, PRNG-fördelning, spriteflimmer, ljud, reset, controller, långtidsspel och säker byteidentisk städning: NOT_RUN eller endast äldre begränsad evidens. Det går därför inte att besvara om dolda allvarliga fel finns, om Dual2 är tekniskt lämplig för slutpaketering eller om städning är värd risken. Ingen ny reproducerad produktbugg har påvisats i de begränsade kontrollerna; det betyder inte att sådana saknas.

## Fortsättning till MAIN

Återställ Xvfb på ett godkänt sätt och kör faktisk oförändrad officiell bootstrap till SMOKE_PASS. Kvalificera Gopher 0.57.2 och Stella, genomför den bindande orderns hela käll-, native-, timing- och spelrevision, dokumentera återstående täckningsluckor och eventuella reproducerbara fynd, och lämna därefter ny separat HEALTH-slutbedömning. Ingen produktändring är föreslagen av denna kontrollpunkt. STOP → MAIN XX.
