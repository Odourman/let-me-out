# Reproduktion och arkivlayout

Slutpaketet innehåller den oförändrade accepterade delleveransen som `evidence/accepted.zip`, nya resultat och native byggen, Actions-artefakter inklusive Stella 7.0-binär, samt diagnostikens källor. `SHA256SUMS` använder endast relativa sökvägar. Kör från paketets rot: `sha256sum -c SHA256SUMS`. Ursprungliga negativa verktygsförsök sparas.

## Native bygge

Checka ut native källcommit `8d36cd4ecfaba3066f1e1d92be0ec021758bb6ce` i separat arbetskopia. Återställ den godkända gemensamma toolchainen enligt dess aktuella instruktioner. Använd dess native DASM, inte en Python-assembler. Den accepterade faktiska SMOKE_PASS-loggen finns i accepted.zip. Kör:

```
python3 tools/reproduce_f466d.py /absolute/repository /absolute/kit/bin/dasm /new/build
(cd /new/build && sha256sum -c SHA256SUMS)
python3 tools/stack_cfg.py /new/build /new/stack-analysis.json
```

Stackskriptet verifierar samtliga instruktionsbyte mot ROM, täcker exakt 7360 kodbyte, följer F6-hotspots och balanserar stacken. Jämför dess rapport med `evidence/new/stack-cfg.json`. Det är en konservativ kontrollgraf med dokumenterade giltighetsantaganden, inte en allmän 6502-bevisare.

## Stella

De två workflowfilerna är de faktiskt exekverade recepten. Första jobbet bygger release 7.0 och arkiverar binär/patch/loggar. Andra receptet återanvänder binären via artifact16001858186 från run47683391000 och kör tre fixturer i vardera 6.7.1/7.0. Slutligt rättat recept använder bankmedveten `stepWhile`, inte `runToPc` för banköverskridande stopp. Ursprungligt `runToPc` till Frame inom videobanken är oförändrat.

Artefakterna med suffix `bank-aware` är godkända registeråterspelningar. Tidigare suffixlösa sampled-artefakter är avsiktligt bevarade negativa transportförsök och ska inte räknas som godkända sessioner trots grönt Actions-jobb. Kvalificeringen är separat från transportstatus.

```
python3 tools/qualify_stella.py /unpacked/health-e/stella-sampled /accepted/replay/00000.jsonl --sampled
python3 tools/qualify_stella.py /unpacked/health-e/stella70 /accepted/replay/00000.jsonl
```

Jämför initial120, full raster, PC/bank, fysiska pins och alla120 post-byte. INPT4 bit7 är semantiken; dess låga oanvända bits kan skilja. Naturfixturerna kommer från accepted.zip och originalets aggregate.json. W012 B kontrolleras med faktisk ROM-hash, inte en äldre katalogetikett.

## Lokala riktade SP-/ljudprov

De lokala diagnostikskripten förutsätter följande arbetslayout: `let-me-out/` = native checkout, `closure-inputs/accepted/` = uppackad accepted.zip, `tools/gopher2600` = kvalificerad stock0.57.2 med SHA801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da. Kopiera de två closure-skripten från paketets tools till arbetsroten och kör där:

```
python3 closure_targeted.py
python3 closure_audio_priority.py
```

De använder originalets capture.Session/PEEK, stock HEADLESS och tröskelbreaks för SP. Ljudproven ändrar A/PC vid en verklig audio-call-frame och är diagnostiska subrutinprov. De är inte controller-only historik. Förväntad reset är källans nytt-spel-beteende, inte meny. Den ursprungliga felaktiga assertionen och efterföljande kvalificering av samma 201 sparade rutor finns kvar i evidensen.

## Återanvänd evidens

PACH bounded ZIP SHA9bab0e359abb4b3d7dc39681f268603f7cb9a97e34cf90cf7f2a58160684a426 finns i officiell Drive enligt PACHINKO VII:s slutrapport. Utvalda faktiska JSON/JSONL och kontrollerade sammanfattningar ingår. Alla dess inre ZIP-CRC kontrollerades i denna fortsättning. Den tidigare miljonkampanjen och femminuters-PCM-körningen är återanvända, inte nya körningar.

F4.6.6 D är fryst. Ingen automatisk reparations-/merge-/releaseåtgärd finns i dessa hjälpskript.
