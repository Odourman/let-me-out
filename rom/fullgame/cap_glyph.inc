 IF ROOM_VIDEO && PF_PAIR_COPY
 include "pair_copy_mark.inc"
 ELSE
CapGlyph:
 ; A is $80 after HMOVE, clearing the missile enable before it reaches SF.
CapHeadDisable:
 sta ENAM1
 iny
 lda CapPlayerNext
 sta GRP0
 lda #$26
 sta COLUPF
 lda.w CapWallColor
 sta COLUPF
 jmp GlyphP1
 ENDIF
