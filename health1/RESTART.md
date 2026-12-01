# Återstart efter miljöavbrott

Bas94da4f89fce0a7254272da9bc6b4fa717604aebb. Sourcepin37cb8dcdef9e1a6af9549753abae711437be6991. Testharnesspinbeba46ea33518bcaa661f8574fa92a648ad458c2. Använd denna granskningsgren och läs levande MAIN/Issue31 innan portning. Ingen tyst basändring eller produktionsintegration.

Bygg via health1/dasm-final och samma fullgameflags som TO_ROM_DEVELOPMENT_V.md. Alla HEALTH-flaggor är0som default. Workflow health-recovery.yml visar exakt pinnad installation, bytekontroll, native emulator och CPU-only checks. Dess manuellt startade motsvarighet är python3 health1/recover_checks.py EDGE OUTPUT, där OUTPUT innehåller baseline.bin, candidate.bin, native .lst/.sym och baseline-map-service.sym från de två byggena.

Native recovery46618096444 är avslutad 2/2SUCCESS, men spelet LONG_STRESS_FAIL. Basens16x263 korrigeras i360frame-vittnet, samtidigt som TOP4124 och BOTTOM1751 fortfarande fallerar. Inga10000+PASS påstås.

Raw inputs ligger som verkliga TX-hexrader i stress.log/play.log/visibilityloggarna i de frysta Actions-artefakterna. Återspela STICK LEFT, STEP FRAME och PANEL HOLD/RELEASE RESET. Inga POKE i controllerpopulationen; fixtures är separat märkta. Health-stress ska stoppas vid första rasterfel.

Råarkivens manifest och SHA finns i CI_VERIFIED_SUMMARY.json. De expires2027-03-01 på GitHub; permanent källkod/ROM/sammanfattningar finns i Git. Original-Drive-evidens och Master Spec finns kvar på sina ursprungliga platser. Ny Drive-byteuppladdning kunde inte göras när körmiljön försvann.

Nästa mätning: budgetera TOP:s VBLANK-planering med key+shot och BOTTOM:s overscan/Touch/InitRoom/RNG-rejection. Full bankad CFG/aliasliveness, global76c, riktig Stella/PCM-A/A/A/B, generell rendering och stabil långstress återstår. Ingen bakgrundskörning fortsätter efter denna leverans.
