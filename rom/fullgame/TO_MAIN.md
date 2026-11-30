## TO_MAIN_FULLGAME_BANK_AND_FORMS_CHECKPOINT

**Spelbar enrumscheckpoint. Fullgame-acceptans kvarstår.** `DEVELOPER_OBSERVED` · `INDEPENDENT_VERIFICATION=NOT_RUN`.

Från `139593764a57ab3c99c8c910c4090ea101dd6ede` på separat fullgame-gren. De frysta V02-katalogerna bevaras.

- **PASS:** två reproducerbara DASM-ROM:ar på 16 384 byte F6. Båda körde 120/120 bilder med 262 scanlines i Gopher2600 och fullbordade den ordinarie kalla joystickrutten med nyckelupptagning under AV, fysisk utgång, 210 poäng och tre liv. Stock Stella körde ett separat rökprov. Källkod, råloggar, originalbilder och Stella-klipp medföljer.
- Fem form-ID:n ligger i bit 2–3 i de befintliga riktningsbytena. AI läser samma två riktningsbitar som tidigare och skriver tillbaka utan att ändra formen. Formerna i det mätta kallstartsläget var [1,0,1,2,1] och förblev stabila i 120 bilder under verklig rörelse. Nyckelbäraren väljs innan formdraget. De fyra lika-form-kombinationerna kan representeras av den nya uppdelningen av dragets bitar. Alla kombinationers nåbarhet från riktig konsolinmatning och statistisk oberoendeprovning är NOT_RUN. Draget använder en 8-bitars LFSR och två bitar från RIOT-timer och bildräknare.
- **FAIL:** en vit mask hade 0/28 pixlar i mätbilden. Övriga fyra hade 38/38, 38/38, 20/20 och 38/38. Specialvägen för de tidigare fasta små maskidentiteterna är tillfälligt urkopplad i fullgame-bygget för att undvika att måla fel originalform. Därför gäller den gamla 595/600-maskregressionen inte denna nya ROM. Full R1 och naturlig R2 samt 600-bilds-, worst-case stack- och cykelprov är fortfarande öppna.

### Faktisk bankbudget

| F6-bank | Nås via | Användning |
|---|---|---|
| 0 | $FFF6 | Videokernel, PF-sidor $F500–$F7FF, RoomFlags $F800, föravkodning och masker, stubbar från $FF80. Inget generellt fritt intervall påstås här. |
| 1 | $FFF7 | Spellogik, kollisionsbitfält omkring $F39E och adressuppslag omkring $F40C–$F55B. Rasterpaketen har sidstarter $F700/$F800/$FA00–$FE00. Formdraget ligger $FF00–$FF25. $FF26–$FF7F lämnar 90 bytes före gemensamma stubbar. |
| 2 | $FFF8 | 4096 byte reserverat för ny kod eller data. |
| 3 | $FFF9 | 4096 byte reserverat för ny kod eller data. |

Bygget bevisar att videomirrors är identiska före paketering. Runtime skriver till bank 0 där det tidigare skrev till bank 2 eller 3, med samma instruktionslängd och cykelkostnad. Totalt 8192 bytes är därmed faktiskt frigjorda inom det fasta ROM-formatet. Nollorna i aktiva sprite- och karttabeller är layout och data. DASM-listningar bevaras för adressgranskning.

### Fyra kartor och fortsatt integration

G5X-manifestets fyra faktiska kartor har analyserats. Originalet för B har omräknad Git-blob `c32fc656fb5c60d16a5b73e4cea75f86df3e9621`. Den befintliga packningen av kod mitt i PF-tabellerna kolliderar med sex verkliga kartövergångar för B, fyra för C och två för D. Exakta Y finns i kartloggen. Reservbankerna gör en separat event-/kartdatabank möjlig. Ett dynamiskt format måste byggas och mätas innan fyra rum kan växlas i riktig gameplay. HUD, komplett ljud, full rumsprogression och fyra-rums-longplay är NOT_RUN.

De 30 forskningsteknikerna sorterades för detta steg. 01–02, 10, 12, 14–15, 17, 21 och 24 förekommer i den ärvda motorn eller rasterpaketen. 05 och 19 är relevanta för PF- och prioritetsarbetet. 07–09, 11, 13, 16, 18, 20, 22, 25–26 kvarstår som avgränsade raster- eller HUD-spår. 03–04 kräver en visuell kompromiss. 06 är inget substitut för exakta masker. 23 och 27–30 ingår inte i denna kandidat. Inga av de oanvända teknikerna räknas som uppmätta här.

Källpinnar för de andra Atari-projekten sparas. The Cabin visar byggtidsinläsning av pixeldata, mellanrum visar en fristående ROM-kontroll, the-skraun och WRONG-TRACK visar WSYNC-baserade synkvägar. SLUICE PANIC hade bara ett README i den kontrollerade pinnen. Dessa är källobservationer. En fullständig emulatormätning av de fem externa projekten har inte körts.
