 processor 6502

 ; All initial banks fetch the same reset PC. The next instruction
 ; is read from bank zero after the hotspot write.
 ORG $f000
 ds $f80,0
 ORG $ff80
Reset:
 sta $fff6
 ; The dispatcher in bank zero occupies $ff83 after the switch.
 ORG $fffa
 word Reset,Reset,Reset
