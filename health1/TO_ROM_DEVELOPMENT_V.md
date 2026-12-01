# HEALTH I -> ROM DEVELOPMENT V

Bas94da4f89fce0a7254272da9bc6b4fa717604aebb, separat recoverygren experiment/health1-total-technical-audit-20261201-recovery. Ingen produktionsintegration.

Teknik: opt-in HEALTH_FAST_HMCLR, HEALTH_FAST_COLLISION, HEALTH_FAST_CARRIER, HEALTH_FAST_SPAWN, alla0som default. Bygg från rom/fullgame:
HEALTH_DASM=/usr/bin/dasm python3 build.py --dasm ../../health1/dasm-final --edge top --blink 8 --logic-bank2 --progression --dynamic-arcade
Upprepa bottom.

Patch: game.asm, logic.asm, prepare_key_assist.inc, arcade_score.inc, arcade_sound.inc samt tre health_*.inc. Collisionhjälpar i pinnade luckor F9C5/FAAD; spawnhjälp i den gamla HitBox-allokeringen. Nyare kodlayout kräver ny ORG-/anropar-/aliasgranskning. Första bank1-init optimeras inte; endast runtime LOGIC_MAP. Tmp måste bevaras, MapPtr low=0, Tile/MapSavedY får vara scratch. HMOVE-väntan ändrar X när X är död före kernel; vänta24cykler före HMCLR-instruktionen.

Vinst392->220 maxcykler HitBox; modulo5 max270->44; modulo7 bounded38–43; observerad naturlig stack8->6. Kostar107bank2byte. Vissa korta paths är långsammare. Ingen synlighetsvinst.

STOP: långstress fortfarande FAIL, TOP4124 (sen VBLANK), BOTTOM1751 (overscan InitRoom). Bevara input seed403/404 och reset HOLD/RELEASE varje1800frames. Se recover_stress.py. Dess rålogg har verkliga kommandon, inga POKE. 10000 är mål och loopen stannar vid första rasterfel.

MAIN måste besluta integration. Inga masker, logiska XY, antal, AI, poäng, RNG-dragsekvens, paletter, flicker, mapper eller PAL får ändras. Ingen merge/release/egen Verification. Granska aktuell ROM DEVELOPMENT-HEAD före portning; HEALTH skriver inte den grenen.

Kör recoveryworkflowens native bygg/hash/assertions/prober; därefter självständigt full Stella/PCM/all-path stack. Full renderer/R2/PF är fortsatt FAIL. Kopiera inga historiska positiva siffror till produkt-PASS.

Källor/verktyg: GitHub och Google Drive. Kontrollera mottagarens åtkomst automatiskt och hämta frysta original via anslutningarna. Faktiskt sourcecommit37cb8dcdef9e1a6af9549753abae711437be6991, verifierad Health-CI46618096444. Dessa överlämningar startar inte mottagarchattar automatiskt.
