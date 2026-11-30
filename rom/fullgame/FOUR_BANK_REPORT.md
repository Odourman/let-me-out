## TO_MAIN_FULLGAME_FOUR_BANK_BOOT_AND_MAP_COLLISION

**Spelbar utvecklarkandidat med verifierad fyrabanksreset. Fullgame FAIL.**
Bas `639ebee4c9387cebd4a74f3cc1c3d2e69144ae71`.

- **Reset PASS i emulator.** Alla fyra bankerna innehåller NMI-, RESET- och IRQ-vektorer till $FF80 och samma `STA $FFF6` vid den adressen. Bank 0:s följande instruktion vid $FF83 hoppar till $F000. Gopher tvingade aktuell bank före resetinstruktionen, verifierade båda PC-stegen och tog samma bild och RAM-status från alla fyra startlägen i TOP och BOTTOM. Separata stock Stella-processer med `-startbank 0/1/2/3` gav start- och joystickbilder i TOP. Fysisk power-on NOT_RUN.
- **Kartkollision PASS i 40 avgränsade CPU-fixturer.** Samma ROM har de fyra oförändrade auktoritativa kartornas kollisionsdata. B2-källans blob verifieras i byggaren. Bank 2 kör hela speluppdateringen i vald kandidat. Det gör ett bankval per speluppdatering istället för två per kollisionspunkt. Ett diagnostiskt rumsvärde valde faktiskt alla fyra tabellerna. De 40 testen visar Carry och bevarat Y för riktiga vägg-/gångkoordinater. Debuggerfixturen är separat från joystickbevis.
- **Timing:** Fryst 639ebee och resetkontrollen gav 264 rader vid bild 387 på samma TOP-lure. Byte per kollisionspunkt gav 267 för A-varianten och 341 med rumsväljaren. Tidig helbanksvariant gav 307. Den valda helbanksvarianten bevarar form-ID under omstart i samma rum, vilket flyttar bort formdraget från dödsvägen. Den klarade **515/515**. Tidigare uppmätt sen återkomst för punktvarianten var SL263 i overscan. Detta är en konkret uppmätt budgetöverträdelse för den provade metoden, ingen generell omöjlighet.
- **Spel PASS inom enrumsprovet.** TOP och BOTTOM klarade 600 sammanhängande 262-bildrutor per kant i rörelseprovet. Ordinarie joystick från kallstart med AV-upptagning nådde 210 poäng, tre liv och fysisk utgång på båda kanterna. RIOT-stackprovet vid kollision nådde SP=$F7 på båda. Heltäckande worst-case för alla 76-cykelvägar eller 128 RIOT-byte NOT_RUN.
- **Fullgame fortfarande FAIL.** Det lagras fyra kartor för kollision, men verkligt rumsskifte och ett gemensamt PF-raster för B/C/D är inte integrerade. Renderer och progression spelar rum A. I det mätta spriteprovet var vitpixelutfallet 38/38, 28/28, 0/38, 20/20, 37/38. Komplett R1/R2, HUD, ljud och fyra-rums-longplay accepteras därför inte. Den separata punktbankade metoden är inte den levererade standardkandidaten.

**Bankkarta:** Bank 0 video. Bank 1 startlogik/forminitiering och de ärvda R2-rasterpaketen. Bank 2 speluppdatering, befintlig A-kollision och B/C/D vid $FA00/$FB00/$FC00. Bank 3 reserverad, 4087 övriga byte och 9 reset-/vektorbyte. Samtliga banker är 4096 byte och positionsgemensamma där hotspottrampolinerna kräver det.

**Teknisk nästa återstående integration:** PF-händelser för fyra kartor måste vara förberedda före tidiga vänster-PF-deadlines. Använd en kompakt per-rad-plan som kan delas med kollisionsvalet. Provets punktvisa bankväxling överskred redan overscan, vilket talar för helbankslogik även när renderingen delas upp.

`DEVELOPER_OBSERVED` · `G5_FORMAL_OPEN` · `INDEPENDENT_VERIFICATION=NOT_RUN`.
