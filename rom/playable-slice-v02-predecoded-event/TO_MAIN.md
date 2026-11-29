## TO_MAIN_V02_R2_PREDECODED_FIVE_ROW_EVENT_INTEGRATION_TEST_ONLY

**Utfall · integrerad spelbar delreparation.** `DEVELOPER_OBSERVED` · `TEST_ONLY` · `G5_FORMAL_OPEN` · `INDEPENDENT_VERIFICATION=NOT_RUN`.

Utgått från `d9e8b56359860ebb2f6772fc5b26e8672ee03c02`. Den frysta återställningspunkten är `efe23bde3a1b6c6edbfc4fbf9f96c3f95dddd66a`. I riktade prov kör den riktiga V02-kön femradssekvensen via F6-bank 1 och återgår till ordinarie rumskärna. P0:s och SM:s originalrader kopieras från speldata under VBLANK. KeyX/KeyY läses från spelets RAM. Den gula nyckelns originalform kommer från ROM. De fem raderna har ingen löpande Y- eller pekaruppdatering.

### Faktiska resultat i TOP och BOTTOM

| Bygge | Prov | Gopher2600 |
|---|---|---|
| 6 | PX24, PX60 och PX104. Levande KeyY ändrad från 153 till 148. | 14/14 gula nyckelpixlar, 32/32 spelare, 262 rader. Tre fulla NPC-masker i samtliga prov. SM 20/20 utom PX60 där spelaren upptar de exakt 15 överlappande pixlarna. Inga extra gula eller vita pixlar under PÅ. |
| 7, 8 | Verkliga kartövergångar med två respektive en PF-skrivning. | 14/14 nyckel, 32/32 spelare, fyra hela masker, 262 rader. Bruna koordinater identiska med kontrollen. |
| 9 | Tidigt och sent M0-skott i stabilt väggband. | 14/14 nyckel, 32/32 spelare, fyra hela masker, 1/1 skottpixel, inga extra objektpixlar, 262 rader. |
| 10 | Två PF-skrivningar tillsammans med tidigt eller sent M0-skott. | 14/14 nyckel, 32/32 spelare, fyra hela masker, 1/1 skottpixel och 262 rader. Tidigt skott färgar exakt den bruna kontrollkoordinaten (32,134) gul. Sent skott ger identisk brun koordinatmängd. |
| 11 | RAM väljer KeyX85 eller KeyX88 i samma ROM. | 14/14 nyckel på båda X, 32/32 spelare, fyra hela masker, inga extra gula/vita pixlar, 262 rader. |

Ovanstående rasterprov har dokumenterad RAM-fixtur. Mode 6 ger 0/14 i samma band under AV. Då syns även kontrollens äldre P0-fel på en saknad och en extra gul pixel vid PX24. Mode 6 faller tillbaka till ordinarie rendering med aktivt M0 och visar 0/14 i det riktade tidiga skottfallet. Mode 9/10 prövar den nya skottvägen separat.

### Spel och timer · mode 6

- TOP och BOTTOM körde varsin sammanhängande 600-bildsserie med exakt 262 rader och samma bildkoordinater och RGB som den timerreparerade referensen. Referensresultatet var 595/600 kompletta femmaskersbilder.
- Båda gav 10/10 riktade skott, exakt låst brun dörr, 256/256 helt svarta öppningspixlar och inre PF-avvikelser 16/16/16. Kallstartrundorna använde joystick utan RAM-skrivning och fullbordade fysisk exit med 210 poäng och tre liv både vid PÅ-upptagning i fas 5 och AV-upptagning i fas 8. AV-rutten visade 48/48 korrekta PÅ-bilder och 21/21 AV per kant. De fullbordade rundorna visar den verkliga döds-/upptagningslogiken. Aktivering av det nya femradsbandet på en naturligt inträffad konflikt under en komplett joystickrunda är NOT_RUN.
- TOP återspelade 515/515 med 262 rader, inklusive det tidigare felet vid bild 387. Vid den uppmätta sena spelreturen läste LDA INTIM `$FD` på SL257 och BMI valde den reparerade vägen. Nästa WSYNC gick till SL258. Mer extrema timeröverdrag är NOT_RUN.
- Stegningen visar bank 1:s direkta inträde vid CL145 och det indirekta tvåpositionsinträdet vid CL151. Relativt radstart CL−68 betyder CL151 cykel 73. WSYNC kräver där de sista tre cyklerna. Två-PF-radens WSYNC startar vid CL148, cykel 72. Råloggar och DASM-listningar täcker denna kod. Historiskt negativt prov med löpande INY på den fullbelagda raden gav 263. Spåren visar de uppmätta vägarna. Generellt bevis för alla rastervägar är NOT_RUN.
- Fem P0-byte, fem SM-byte och händelsens styrfält återanvänder planerarens och den inaktiva assistens RIOT-adresser. Det uppmätta kollisionsstackprovet nådde SP=$F7, åtta stackbyte. Föravkodningen kör via ett anrop och F6-stubbarna använder hopp. Nytt heltäckande livstids-/worst-case-stackbevis är NOT_RUN.

### ROM-budget och återstående arbete

Samtliga publicerade kandidater byggs till 16 384 byte standard F6. Bygge 0 byggdes byteidentiskt med den frysta timerkontrollen. Den nya koden ligger i verifierat avsedd utrymmeslayout med fysiska bankgränser och gemensamma växlingsadresser. `evidence/rom-layout.txt` jämför faktiska byteskillnader per bank. Bygglistningar, temporära banker och överblivna analysskript ligger utanför själva ROM:en. Nollfyllda masktabeller och alignments används för adress-/sidlokalisering och bedömdes därför inte som borttagbar kod. Heltäckande dödkodsrevision av hela spelmotorn är NOT_RUN.

**Full R2-acceptans återstår.** De provade delvägarna täcker specifika KeyX- och SM-faser. Det finns ännu ingen ROM i leveransen med generell aktiv kombination av varierande X/Y, M0 och samtliga PF-övergångar. Dessutom är mode 7–11:s fulla spelregressioner NOT_RUN. En konkret gräns är att det indirekta bandinträdet redan använder 76/76 cykler. Nästa tekniska metod är att välja ett komplett ROM-paket i VBLANK för position, PF-delta och M0, och behålla det indirekta hoppet som enda val vid rasterinträdet. Att lägga koordinat- eller PF-grenar i själva inträdet skulle förbruka WSYNC-fönstret. Fem levande NPC på samma Y är separat R1, historiskt 2/5 fulla masker.

DASM 2.20.14.1 producerade alla ROM. Gopher2600 v0.57.2 utförde pixel-, bussnära instruktion-, RAM- och timingtest. Den aktuellt publicerade linuxfilen matchade releaseobjektets digest `801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da` och inbyggd commit `2af86eb725739adbf3d9d45cea2ed69eea57da2a`. Den äldre miljörapportens binärhash skilde sig, så den kontrollerades mot aktuell release före körning. Stock Stella 6.7.1 körde riktat joystick-rökprov med bilder och klipp. Full pixelparitet i Stella och Atari-konsoltest är NOT_RUN. Det frysta tekniska underlaget och de publicerade arbetskällorna låg till grund för ändringarna. Projektets Drive-mapp svarade HTTP 200. Återläsning av alla originalbilagor i Drive under den här återupptagna sessionen är NOT_RUN.
