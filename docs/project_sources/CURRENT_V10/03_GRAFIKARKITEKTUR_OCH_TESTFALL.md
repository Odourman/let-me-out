# LET ME OUT! – GRAFIKARKITEKTUR OCH TESTFALL / V10

MAIN XIX · 2026-12-14. Daterad navigation, inte canon, arbetsorder eller verifieringsbevis. Kontrollera alltid [levande status](https://github.com/Odourman/let-me-out/blob/main/docs/CURRENT_AUTHORITY_STATUS_AND_WORK_QUEUE.md), [AGENTS](https://github.com/Odourman/let-me-out/blob/main/AGENTS.md), relevanta Issue #31-beslut, fryst ROM/källa och [Drive-original](https://drive.google.com/drive/folders/1HJwAJlT0TZpvR93g8MtmpCtg0iZVjw7u). Senare uttryckligt användarbeslut ersätter endast angiven del av äldre original. Använd aldrig Memory eller projektbilagor som ersättning för levande original.

## Skyddade krav
F6 4x4KiB NTSC, 262 reguljära scanlines, <=76 CPU-cykler/scanline,128 RIOT-byte inklusive stack. Svart bakgrund, brun PF, gul spelare, fyra vita androider, guldnyckel; fyra ursprungliga 8x9-former. Bevara godkänd faktisk dörr/HUD/sprites/färger/kartor/ljud/kollision. Ingen ny grafikteknik auktoriserad. [Historisk grafik V9](https://github.com/Odourman/let-me-out/blob/main/docs/project_sources/CURRENT_V9/03_GRAFIKARKITEKTUR_OCH_TESTFALL.md).

## Dual2 oberoende bevis
[Rapport](https://github.com/Odourman/let-me-out/blob/12aa0f12697ca5a531022022cceb0d53807f67c6/verification/dual2-independent-risk-20261214/REPORT.md) · [rå-ZIP](https://drive.google.com/file/d/19B2hivPNwJhpVuwrecOpcOu6uBvhHCIm/view). F6 SHA 34af246f12042807bc3ebc82d20a3e0a2751a081b12f0d242c1df6b70f5fc64b. Ny SMOKE_PASS, två oberoende native-byggen exakt kandidat, off exakt1.0. 66 budgetförsök,48 jämförelser37 admit/11 deny, alla12 klasser admitted och 262/no sampled expiry. Full-shot utan kredit worst envelope1017 vs1024 underflow, +7 (+6 med extra read debit). Faktisk testad snäv klass hade122 cykler kvar vid WaitBlank, inte observerade sju. Villkorad modell giltiga tillstånd/RIOT/F6/WSYNC inklusive konservativ hel rad vid exakt fasgräns; full/partial min7/31; tidig rejection50/89. Ingen ny RAM, statisk stack6; tidigare sampled visible74/HUD75. Alla256 modulo-värden och88160 giltiga kartankare exakt; high FinalMod +6/+8 cykler, valda callers testade.
11 HEALTH,40 gate/timing,25 gamla nekade rörelsefixturer all262, inga sampled expiry, min underflow198 i40 fall, W008266; arkiverade301 granskade. 640 nya +2740 granskade rörelsesteg utan observerad olaglig fysisk överlappning/väggpenetration; originalets väggfixturer200/200 matchade, peerbanor inte universellt identiska. 22 HUD,236 nya ljudregister/state-matchningar, inga kronologiska scorefel i granskade historiker; ingen full ny PCM eller kernelkampanj.

## Rörelse och flimmer
Fem naturliga historiker10199 reguljära262; 598/600 kvalificerade fria vertikala tillfällen framryckning. Ny oberoende historik1199 reguljära,35/35, alla fyra rum. Kall replay f2778/2783 B två nekade steg (android X64→67→70,Y44), f2788 Y42, återhämtning10 frames (~0,167s). Inget längre observerat klassificerat fel i detta urval, inte garanti för alla tillstånd.

| Pixelurval | Helt frånvarande | Max följd | Nära spelaren |
|---|---:|---:|---:|
| Historiska 1606 fångade | 217/3894 | 4 | 5/97 |
| Tidigare 900 | 46/1641 | 1 | 4/80 |
| Oberoende 1500 | 533/4670 | 3 | 26/83 (31,33%) |
| Utvecklarens nya 2400 | 448/7839 | 1 | 28/247 |
| Ny oberoende 1200 | 162/3464 | 1 | 9/77 (11,69%) |

1.0 på samma1500-input:209/4883, nära4/51; Phase-Aware525/4411, nära10/97. Olika spelbanor och exponeringsdenominatorer, inte identiska poser eller population. Användarens begränsade flimmertillåtelse är inte generell numerisk acceptans. Max2 tekniskt mål ej uppfyllt globalt. Fysisk Atari-test och mänsklig synlighetsbedömning återstår.

Vid framtida avgränsad order: exact ROM/control/off/twin, faktiska controller pins, kallstartsreplays och tydligt märkta POKE-fixturer; RGB/TIA, hela/delvis/frånvarande per individ, max följd och nära exponering. Testa key/player/shot/death/riktning/wall/peer/budget/rum/score/AV/raster/stack. Bevara historiska negativa prov. Ingen ny testorder här.
