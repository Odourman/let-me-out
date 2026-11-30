PairInstall:
 ldy Actor
 lda NX,y
 clc
 adc #3
 cmp QueueX,x
 bcs PairKeepX
 sta QueueX,x
PairKeepX:
 jmp PairMark
