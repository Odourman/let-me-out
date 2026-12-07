 ORG $f3a0
P3Start:
 ; InitRoom already clears C9 shadow history in both banks.
 ; Zero-history restart also harmless when no actor was rendered.
 lda LastDrawn
 bne P3StartReady
 sta Packed3Age
 IF PACKED3=4
 sta Packed3Rotor
 ENDIF
P3StartReady:
 jmp D3Plan
 IF * > $f3c6
 ERR
 ENDIF
