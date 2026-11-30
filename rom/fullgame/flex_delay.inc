; Variable second RESP phase. The code address is selected once in VBLANK.
FlexDelay7:
 nop
FlexDelay5:
 nop
FlexDelay3:
 jmp FlexDelay0
FlexDelay8:
 nop
FlexDelay6:
 nop
FlexDelay4:
 nop
FlexDelay2:
 nop
FlexDelay0:
 lda (HPairPtr),y
 sta GRP1
 sta RESP1
 iny
 cpy HPairEnd
 beq FlexFinished
 jmp FlexLoop
FlexFinished:
 jmp HPairExit
