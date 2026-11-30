 IF HKEY
 include "hpair_key_loop.inc"
 ELSE
 IF HRETRIG
 include "hpair_retrigger_loop.inc"
 ELSE
HPairLoop:
 sta WSYNC
 nop
 nop
 nop
 nop
HPairBody:
 lda (P0Ptr),y
 sta GRP0
 lda (P1Ptr),y
 sta GRP1
 nop
 nop
 nop
 nop
 nop
 nop
 nop
 nop
 lda (HPairPtr),y
 sta GRP1
 iny
 cpy HPairEnd
 bne HPairLoop
 jmp HPairExit
HPairMark:
 lda ObjectBit,y
 ora Rendered
 sta Rendered
 dec Omitted
 rts
CapGlyph = HPairBody
 ENDIF
 ENDIF
