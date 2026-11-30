; Entry c50. 20 cycles of delay, then HMOVE at c70.
LateTail:
 lda #3
 sec
LateWait:
 sbc #1
 bne LateWait
 nop
LateMotion:
 sta HMOVE
 sta WSYNC
LateGlyph:
 jmp GlyphBody
