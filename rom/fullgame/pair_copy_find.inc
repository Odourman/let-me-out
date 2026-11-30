PairFindSlot:
 stx Actor
 lda NX,y
 clc
 adc #3
 sta SortJ
 lda SetupRows,y
 adc #80              ; NX+3 cannot carry
 sta MinSetup
 ldx SortI
PairSlotNext:
 dex
 bmi PairNoSlot
 lda QueueX,x
 cmp SortJ
 bne PairSlotNext
 lda QueueY,x
 cmp MinSetup
 bne PairSlotNext
 jmp PairInstall
PairNoSlot:
 rts
