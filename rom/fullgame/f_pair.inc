 ; Only one selected P1 band; same native mask and Y, exact copy spacing.
 ; No later P1 events. Any P0 assist excludes both chosen identities.
 ORG $f5b2
FPair:
 lda INTIM
 cmp #14
 bcc FPairDone
 lda QueueColor
 cmp #$0e
 bne FPairDone
 ldx #4
FPairAnchor:
 lda D3ActorBits,x
 bit ChosenMask
 bne FPairFound
 dex
 bpl FPairAnchor
 rts
FPairFound:
 lda Life,x
 bpl FPairDone
 lda NDir,x
 and #$1c
 sta PlanMin
 ldx #4
FPairScan:
 lda D3ActorBits,x
 bit ChosenMask
 bne FPairNext
 lda Life,x
 bpl FPairNext
 lda NY,x
 cmp PlanOrigin
 bne FPairNext
 lda NDir,x
 and #$1c
 cmp PlanMin
 bne FPairNext
 lda NX,x
 sec
 sbc QueueX
 bcs FPairAbs
 eor #255
 adc #1
FPairAbs:
 cmp #16
 beq FPair16
 cmp #32
 beq FPair32
 cmp #64
 bne FPairNext
 lda #4
 jmp FPairInstall
FPair16:
 lda #1
 jmp FPairInstall
FPair32:
 lda #2
 jmp FPairInstall
FPairNext:
 dex
 bpl FPairScan
FPairDone:
 rts
 IF * > $f607
 ERR
 ENDIF
