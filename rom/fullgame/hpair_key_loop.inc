HPairLoop:
 sta WSYNC
 nop
 nop
 nop
 nop
HPairBody:
 lda (P0Ptr),y
 sta GRP0
 lda #0
 cpy BLine
 bne HKeyNoShot
 lda #2
HKeyNoShot:
 sta ENAM0
 lda (P1Ptr),y
 sta GRP1
 lda #$0e
 sta COLUP1
 nop
 nop
 nop
 lda (HPairPtr),y
 sta GRP1
 IF UNIFIED
 lda HPairActor
 ELSE
 lda #KeyColor
 ENDIF
 sta COLUP1
 iny
 cpy HPairEnd
 bne HPairLoop
 jmp HPairExit
CapGlyph = HPairBody
