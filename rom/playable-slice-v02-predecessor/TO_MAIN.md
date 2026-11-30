## TO_MAIN_V02_R2_WHOLE_PREDECESSOR_AND_KEY_TRANSITION_TEST_ONLY

**Spelbar P0-reparation i den naturliga föregångarsekvensen. Full R2 FAIL.** `DEVELOPER_OBSERVED` · `TEST_ONLY` · `G5_FORMAL_OPEN` · `INDEPENDENT_VERIFICATION=NOT_RUN`.

Utgått från MAIN:s aktuella start `677773e505043827b73e30c212da322678ec9d98`. Timerkontrollen, den tidigare spacing-kandidaten, den exakta originalfallbacken och de två separata layoutmisslyckandena används som oförändrade referenser.

### Försök 1 · bankad föregångare med förberedd P0, kandidat 14

När SM:s annars korrekta uppställning på kö-Y232 blockerar nyckelns inträde på kö-Y234 byter den nya planen redan vid Y232. Bank 1 utför två föregångarrader och faller sedan in i det befintliga femradspaketet. VBLANK väljer paketet från aktuella spelkoordinater, sparar två originalbyte för P0 och minskar det förberedda RESP1-värdet med två grovsteg. Därmed ryms de extra GRP0-skrivningarna med den befintliga RESP1-fasen. Ingen ny gren har läggits på det redan fulla rasterinträdet.

| Prov | Nyckel | Gul spelare | Vit grafik | Rundresultat |
|---|---|---|---|---|
| BOTTOM PX60/PY151, verklig drop, kandidat 14 | 14/14 på de två aktiva PÅ-bilderna. 14 andra PÅ-bilder 0/14. 8 AV-bilder 0/14. | 32/32 på båda aktiva bilderna, jämfört med 28/32 i kandidat 13. | Den fjärde masken saknas. Ena aktiva bilden har dessutom sju saknade och sju extra SM-pixlar. | Joystick och fysisk utgång 210 poäng/3 liv, 262 scanlines. Full objektacceptans FAIL. |
| TOP PX60/PY151, samma verkliga drop | Samma nyckelutfall och naturligt inträde. | 32/32 på båda aktiva bilderna. | Samma masker och avvikelser. | Den naturliga utgångsrutten avvek från förväntad position. Full runda FAIL. |
| TOP/BOTTOM PX24/PY151 | Det gamla tvåfaspaketet träffas i verklig spelkonflikt. 7 PÅ-bilder 14/14, 8 PÅ-bilder 0/14, 9 AV-bilder 0/14 per instrumenterad sekvens. | Skyddad i den ordinarie grenen. | Den redan saknade masken kvarstår. | BOTTOM fysisk utgång 210/3, TOP:s vägkontroll FAIL. |

PC för naturligt BOTTOM PX60-inträde är $FE00, SL195 CL151. Retur $F9A6, SL202 CL148. I den separat stegade matchande fixturen börjar GRP0-skrivningarna på SL196 CL−59 och SL197 CL−50. RESP1 på SL196 börjar vid CL34 och HMOVE på SL197 vid CL−68. Inträdet använder tre cykler för WSYNC efter CL151 och upptar hela 76-cykelbudgeten. Den stegade fixturen har 14/14 nyckel, 32/32 P0, tre hela maskers 28/38/20 pixlar och den utelämnade maskens 0/28, 262 scanlines och inga extra gula/vita pixlar. Föravkodade föregångarbyte återanvänder oanvända köindex 5 till tre fält, utöver de befintliga SM-bytena i index 6. Ingen ny RIOT-adress tas i bruk. Standardkollisionen nådde SP=$F7 per kant. Fullständigt stack-/livstidsbevis för varje geometri är NOT_RUN.

### Försök 2 · ge den utelämnade NPC:n den tidigare P0-köhalvan

Varianterna 15–17 provade befintlig P0-assist med ett tidigare växlingsband. Mode 15 gav 267 rader vid den naturliga key-floor-kontrollen på båda kanter. Mode 16 begränsade assisten till PY151 men gav återkommande avvikande rasterantal. Den sena VBLANK-tracen nådde BlankWait på SL40 CL−2 med INTIM=$C8 och TIMINT=true, alltså efter nollpassagen. Mode 17 ersatte den assisterade P0-läsloopen med fem direkt förberedda originalbyte från bank 1. Den renderade fortfarande fel längd i båda naturliga konflikterna, exempelvis 121/134/148 rader i tre följande avläsningar. Dessa varianter är **FAIL**, inte ersättare för kandidat 14. Denna mätning avgränsar den provade kombinationen av assist och nyckelföravkodning.

### Skyddade prov och TOP-timing

- Kandidat 14 klarade 600/600 sammanhängande bilder vardera TOP/BOTTOM, exakt 262 rader och RGB-identitet mot timerkontrollen. Den kontrollen hade 595/600 kompletta femmaskersbilder. Shot 10/10 per kant. De ordinarie joystickrundorna från kallstart med PÅ-upptagning klarade fysisk utgång 210/3 på båda kanter. Naturlig BOTTOM PX60 bekräftade även AV-upptagning.
- Riktade KX85/88-, PF- och M0-prov med 262-radersutfall finns i fixtures-loggarna. Dörroraklet redovisar den bruna låsta dörren, svart öppning och inre PF separat. Ursprunglig TOP-sekvens 515/515 med 262, inklusive bild 387.
- Den tidigare ensamma TOP-observationen på 263 rader reproducerades inte. Parat replay av exakt samma joystick-/STEP FRAME-ström gav inga avvikelser från bild 24 i de två ROM:arna i både 569-kommandoprovet och 561-kommandoprovet. Det senare extraherar joystick/STEP FRAME ur den ursprungliga instrumenterade körningen och återskapar inte debuggerstoppens emuleringsförlopp. Den oinstrumenterade X105-rundan avvek i position och tappade liv. **Orsaken till historisk 263 är fortfarande INCONCLUSIVE.** Separat bevisad ny VBLANK-regression i varianterna 15–17 får inte blandas ihop med den historiska observationen.
- DASM 2.20.14.1, Gopher2600 v0.57.2 och stock Stella 6.7.1. Stock Stella körde visuellt rökprov med originalbilder och klipp. Oberoende verifiering, Atari-konsol och full Stella-pixelmatris NOT_RUN.

Den föreslagna tekniska reservvägen är att flytta den tidiga NPC-planeringen ur det fulla VBLANK-schemat, exempelvis till ett förberäknat spel-/rendergränssnitt i overscan med bevisat tidigt färdigställande. Då kan föregångarens testade P0-sekvens behållas samtidigt som den saknade NPC:n tilldelas sin plats innan femradsinträdet. Den återstående SM-fasdomänen måste fortfarande täckas. R1 same-Y är separat.
