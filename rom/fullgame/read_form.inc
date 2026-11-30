; NDir packs the stable room form above the two movement bits.
GetShapeX:
 txa
 tay
GetShapeY:
 lda NDir,y
 lsr
 lsr
 and #3
 rts
