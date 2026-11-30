; One copy pair, only when an actor was omitted. Same shape, same Y,
; exact 16-pixel separation. No changes to the simulation or masks.
; Exclude the floor-key lifetime, including its hidden blink sentinel.
CacheCapPlayer = AssistReturn
PlanNearCopy:
 lda KeyState
 and #$7f
 cmp #1
 beq PairDone
 lda Eligible
 cmp Rendered
 beq PairDone
 ldx #4
PairOuter:
 lda Life,x
 bpl PairNextOuter
 lda ObjectBit,x
 bit Rendered
 bne PairNextOuter
 ldy #4
PairInner:
 lda Life,y
 bpl PairNextInner
 lda ObjectBit,y
 bit Rendered
 beq PairNextInner
 lda NY,x
 cmp NY,y
 bne PairNextInner
 lda NDir,x
 eor NDir,y
 and #$0c
 bne PairNextInner
 lda NX,x
 sec
 sbc NX,y
 cmp #16
 beq PairMatch
 cmp #240
 beq PairMatch
PairNextInner:
 dey
 bpl PairInner
PairNextOuter:
 dex
 bpl PairOuter
PairDone:
 rts
PairMatch:
 jmp PairFindSlot
