# Reproduktion och läsordning

Läs `REPORT_TO_MAIN_XX.md` först. Originalordern och tidigare partial finns i Issue #31 och `prior-health-partial.zip`. Alla zipfiler är fristående rådelar; `SHA256SUMS.txt` i samlingens rot täcker varje levererad del och rapporten. Gophers 35-linjers första uppstartsframe måste hållas isär från reguljära frames.

Källan ska alltid vara Git commit `7d1767db256afd6e3342e8d4126601a4c188d16d`, inte HEALTH-branchens HEAD. Se HEALTH-branchens `build-xv.sh` samt tidigare partial för alla DASM-flaggor och miljövariabler; de bygger med godkänd kit-DASM. `LMO_SCOREFLOOR=1 LMO_EMERGENCY=1 LMO_B_GEOMETRY=1` gäller Dual2. Kontrollera ROM-SHA `34af246f12042807bc3ebc82d20a3e0a2751a081b12f0d242c1df6b70f5fc64b`. Feature-off kräver `LMO_EMERGENCY=0` och matchar `0f9a522ae3d6afbd1b65cf41cf29e395a7a3c165777fcd1285ce711c8eedfd23`.

* `actions-backup.zip`: ursprunglig ny smoke, de två Actions-körningarna och första negativa PCM-försöket. Den framgångsrika smoke-artefakten har GitHub-SHA `2b39fa498eec05b5ef4789786462904e081b414ef7357508afb1fe3c12695f67`.
* `cross.zip`: ny smoke, exakt bygg, syntetisk controller-PCM, Stella 6.7.1-fångster, kommandologgar och WAV-analys. GitHub-artifact SHA `91df819164983d1e51d4980d465b66f903791a268b58f70fe35894665bf8faf4`; `continue-on-error` förekommer i workflow, så läs faktiska filer/steploggar i stället för enbart jobbstatus.
* `score-pixels-recovered.zip`: 128 syntetiska native-poängfall och en 700-frame HUD/pixelkörning med tyst video. `score_native.py` använder source-commitens `capture`, `replay` och `map_bank`, stock Gopher 0.57.2 och B-revisionens miljöflagga.
* `recovered-play-model.zip`: två olika startväntetider/kontrollhistorier samt uttömmande poäng- och PRNG-modeller. Python-modellen kräver py65 1.2.0, men är inte Atari-emulering.
* `stress-raw.zip`: 3×2400 frames med passiv, FIRE-hållen och slumpstyrd joystick; observera att passiv körning inte ger progression.
* `visibility-raw.zip`: två controller-pinreplayer med 2400 faktiska PNG, råa RAM snapshots och separata sammanfattningar. Ursprungs-RAM saknas i inspelade pinhistorier och kan därför inte jämföras mot replay; `history_state_divergences: 0` är inte evidens för exakt matchning.
* `gate-100.zip` och `gate-sp.zip`: sammanlagt 200 olika syntetiskt återställda RAM-föregångare från de nya bildreplayerna, scripts, fixtures och råa timer/stackutläsningar. Timing- och SP-mätpunkter är stickprov.
* `audio-register-tests.zip`: 236 riktade händelser mot både Dual2 och feature-off. `audio-verified.zip`: separat syntetisk Gopher-playback och faktisk PCM med lokal astats-analys, ej synkroniserad med tyst gameplayvideo.
* `geometry-cleanup.zip`: kartkomponentmodell, listingsinventering, 870 rörelseobservationer mot geometri, samt isolerat byteidentiskt borttagande av en kommentar. Inget föreslås för införande.
* `lifegate-model.zip`: 196608 syntetiska anrop av faktiska bank-2-instruktioner under py65; ljudrutinen fångas upp vid ingång. Inte native.

Verktygs- och fixturebegränsningar, tidigare villkorad timerreserv och originalhårdvara NOT_RUN ska finnas kvar i alla sammanfattningar.
