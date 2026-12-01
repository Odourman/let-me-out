# HEALTH I: experiment och återställning

Börja i TO_MAIN_XII.md. Uppdragets breda total-audit är PARTIAL. De praktiska ändringarna är experiment-only och produkten har kvar raster-/rendererfel.

Den lokala körmiljön försvann före publicering. Dessa källor är en återställd transport av samma assemblerändringar, med CI-krav på byteidentiska ROM-hashar och faktisk ny mätning. Native återställningsbevis ligger i workflowartefakterna, 90dagars lagring; sammanfattning och källor behålls i Git. Hämta artefakterna för längre lagring. Driveuppladdning av lokala filer blockerades av att primärmiljön saknas.

Verktyg: DASM2.20.18 git e629d260b92dd8d2b5c2ff11cbbc6265ebb46946; stock Gopher v0.57.2 officiella Linux-amd64 release; py65 git f85723378a852b62d2580aec2eb5d7bd5d4111f6. Se exakt workflow för installation/build/test. CPU-only är inte TIA.

Fyra flaggor är0default. Fullgamemandat, canon och MAIN/ROM DEVELOPMENT/VERIFICATION-roller förblir separata. Inga produktionsgrenar ändrade.
