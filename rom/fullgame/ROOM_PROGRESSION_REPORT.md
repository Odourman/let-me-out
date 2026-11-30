# TO_MAIN_FULLGAME_FOUR_ROOM_PROGRESSION

**DEVELOPER_OBSERVED · PARTIAL_FULLGAME · G5_FORMAL_OPEN · INDEPENDENT_VERIFICATION=NOT_RUN**

Fryst start är `2c96a0e5b969e0696c6faeea93d2a99987f99f7f`. Två 16 384-byte F6/NTSC-kandidater finns under `results/room-progression`. Vardera ROM spelar A_OPEN_01 → B_OPEN_02 → C_OPEN_01 → D_OPEN_01. TOP är huvudkandidaten och BOTTOM är jämförelsen. Centrerad X64–95 och samma valda dörrkant i respektive ROM är **PROVISIONAL_NOT_CANON**. Samma gäller kollisionskontrollerade startpositioner i B–D. Kartornas inre geometri kommer från originaldata, inklusive den låsta B_OPEN_02-blobben.

## Implementation

- Bank 0 bevarar A-renderern och den befintliga timerreparationen. Bank 1 bevarar start och A:s avgränsade nyckelkärna. Bank 2 uppdaterar spel och kollisionskarta med en sidpekare för hela uppdateringen. Bank 3 renderar B–D med en delad per-radshändelseplan och kompakta PF1/PF2-tabeller. PF0 står still mellan de fasta kantraderna. Bank 3 använder en extra VBLANK-rad och en färre svart rad före kartans första synliga rad.
- Fysisk passage tilldelar befintliga bonusar och avancerar till nästa rum. Nästa rum startar med fem individer, ny formuppsättning, ny nyckelbärare, stängd dörr och befintligt poäng-/livstillstånd. Efter fysisk D-passage stannar speluppdateringen i logiskt sluttillstånd. Titel- och slutpresentation återstår.
- Resetvektorer och resetstubbar finns kvar i alla fyra banker. Standardbygget utan `--progression` återskapar båda frysta checkpoint-ROM:arna byte för byte.

## Godkända utvecklarprov

| Prov | TOP | BOTTOM |
| --- | --- | --- |
| Kall joystick från A till fysisk passage i D, utan RAM-POKE | 210 → 390 → 570 → 750, tre liv | 210 → 390 → 570 → 750, tre liv |
| Full joystickåterspelning vid 262 scanlines efter uppstart | 1 146 kontrollerade steg | 1 075 kontrollerade steg |
| Sammanhängande 600-stegs rörelseprov per rum, separat passagefixtur | A–D, 262 på varje steg | A–D, 262 på varje steg |
| Låst dörr och motstående yttervägg i riktat RGB-prov | 0 saknade, 0 extra i fyra rum | 0 saknade, 0 extra i fyra rum |
| Upplåst öppning i riktad fixtur | 256/256 svart i alla fyra rum | 256/256 svart i alla fyra rum |
| Start från initial bank 0–3 i Gopher2600 | 4/4 | 4/4 |

Historiska TOP-lure med 515 bildsteg gav inga avvikelser efter uppstart. Kollisionsoraklet gav **40/40** rätt Carry och bevarat Y i bank 2. Stella 6.7.1 gav ett separat körbart start- och joystickprov från initial bank 3 med TOP-ROM:en. Gopher verifierade den aktiva bank-3 PF-vägen genom brytpunkter vid den första fasta innerraden och en faktisk kartövergång. Bank-2-kollisionen i rum B gav SP=$F7 i det uppmätta provet. Fullständig värstafallsstack och 76-cykelgranskning av hela ROM:en är **NOT_RUN**.

## Grafikgränser och negativa försök

- Det riktade stillbildsprovet vid rumsstart hade fem kompletta maskuppsättningar i alla fyra kartor för båda kanterna. Det dynamiska A-provet slutade med 38/38, 28/28, 0/38, 20/20 och 37/38, samma observerade utfall som fryst ROM i samma 600-stegsprov. R1:s likahöjdsprov i B visade 0/28, 0/28, 38/38, 0/20 och 22/22. Den vertikala P1-kön väljer ett schema via `OrderEnd` även när objekten är horisontellt separerade. P0 kan hjälpa ett objekt här. Den uppmätta begränsningen gäller den nuvarande kerneln.
- 20 bruna pixlar saknades per kartbild i det inre riktade provet, med 0 extra. Det rör fem grupper à fyra pixlar på objektens rasterrader. Det fasta dörroraklet bedöms separat. Första bank-3-vägen gav 277 scanlines. Negativa mellanversioner gav 263–264 under spel. Att återställa den korta vanliga spritegrenen och ge planeringen en extra svart rad bevarade 262 i de publicerade spelproven. Tidig nederdörr i bank 3 hade 16 saknade bruna pixlar. Tidigare dispatch till dörrskrivningarna återställde samtliga 16.
- Golvnyckeln kom från riktiga träffar och plockades upp i varje rum. Riktad RGB-återspelning av den faktiska TOP-joystickloggen gav 8 bilder med 14/14 och 4 bilder med 0/14 i varje rum. I rum C kvarstår spelaravvikelsen med upp till sex saknade gula pixlar i samma band, varav fyra på P1-bryggraden och två på en PF-övergång. Inga av dessa tolv bilder i rum C hade aktivt skott. Full R2 med korrekt spelare, fyra kompletta NPC, nyckel, M0 och PF är **FAIL** för det uppmätta spelarkravet och **NOT_RUN** som komplett ägarskapsprov med M0.
- Tre alternativa registervägar byggdes och provades på samma naturliga TOP-rutt. En tidig P0-skrivning vid nyckelbryggan gav kvar sex gula pixelfel i rum C. P0 före P1 på PF-raden gav fyra fel kvar under PÅ och noll under AV. Kombinationen med P0-förladdning under föregående rad i den vanliga P1-omställningen gav samtliga spelar- och nyckelpixlar i de tolv uppmätta bilderna i rum C. Varianten förkastades som huvudkandidat. Den försämrade vita originalmasker i B–D och skapade upp till tio extra vita pixlar i ett D-prov. Huvudkandidaten har noll extra vita i samma 48 naturliga nyckelbilder. Den alternativa ROM:en, dess källdiff och råresultat finns under `evidence/room-progression/variants`. Verifierad delvinst för spelar-/nyckelpixlar räcker ej för full R2 med samtliga andra objekt.
- Full HUD, ljudprofil, presentation, korrekthetsprov för alla spelsystem, full Gopher/Stella-paritet, fysisk hårdvara och oberoende Verification återstår. Stella-klippet är ett start-/kontrollprov. Försöket att spela in långrunda med ljud i stock Gopher RUN stannade i SDL:s refresh-rate-division i Xvfb. Första Xorg-dummyprovet kom vidare till SDL:s DPI-kontroll. Headless-rundorna och deras råa joysticksekvenser är körda separat.

Byggsteg och testkommandon finns i README. `PROGRESSION_SHA256SUMS` gäller de faktiska ROM:arna. Läsbara provutdrag och originalbilder finns under `evidence/room-progression`.
