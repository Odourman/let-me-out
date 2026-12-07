#!/usr/bin/env python3
"""Independent compiled-address and textual live-range review. Not universal alias theorem.
Reads actual native DASM .lst and exact C9 ROM, all four banks.
"""
import re,json,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[1]
byte=R/'rom/let-me-out.bin';assert hashlib.sha256(byte.read_bytes()).hexdigest()=='e9cfc8f6951a71997d87efdeefa4156044d6494c53d53105ca3c0f20b14899c2'
patterns=(r'\b(?:lda|sta|ldx|stx|ldy|sty|inc|dec|and|ora|eor|adc|sbc|cmp|cpx|cpy|bit|asl|lsr|rol|ror)\s+(?:BridgeX|EffectId|Life\+4|\$f7\b|\$a4\b)',)
report={'ROM_SHA256':hashlib.sha256(byte.read_bytes()).hexdigest(),'live_ram_addresses':{'BridgeX_F7':0xf7,'Life_plus4_A4':0xa4,'stack_low_F8':0xf8,'stack_high_FF':0xff},'banks':{},'conditions':['Current exact F47+MUSIC_V4+F_FOUR=1 build only','Static explicit address operands only; does not prove indirect address alias','F7 is not in 8-byte stack reserved F8..FF; A4 fifth Life entry is non-actor for F_FOUR=1','Audio envelope EffectId read/write in legacy path disabled by F47 and MUSIC_V4']}
for bank in ('logic','map-service','video','room-video'):
 lines=(R/'qualify'/f'{bank}.lst').read_text().splitlines();hits=[]
 for l in lines:
  if re.search(patterns[0],l,re.I) and re.search(r'\b[0-9a-f]{4}\s+[0-9a-f]{2}\s',l,re.I):
   hits.append(l.strip()[-180:])
 report['banks'][bank]=hits
print(json.dumps(report,indent=2));(R/'results/c9-f7-ram-static.json').write_text(json.dumps(report,indent=2))
