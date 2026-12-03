 ; Only one selected P1 band; same native mask and Y, exact copy spacing.
 ; No later P1 events. Any P0 assist excludes both chosen identities.
 IF F_MULTI
 ORG $f3f5 ; verified unused boot-bank gap before HudRow3
 ELSE
 ORG $f5b2
 ENDIF
FPair:
 lda INTIM
 IF F_MULTI
 cmp #19
 ELSE
 cmp #14
 ENDIF
 bcc FPairDone
 lda QueueColor
 cmp #$0e
 bne FPairDone
 ldx #NPCCount-1
FPairAnchor:
 lda D3ActorBits,x
 bit ChosenMask
 IF F_MULTI
 beq FPairAnchorNext
 lda NX,x
 cmp QueueX
 bne FPairAnchorNext
 ldy NY,x
 lda D3SetupTable,y
 cmp QueueY
 bne FPairAnchorNext
 sty PlanOrigin
 jmp FPairFound
FPairAnchorNext:
 ELSE
 bne FPairFound
 ENDIF
 dex
 bpl FPairAnchor
 rts
FPairFound:
 lda Life,x
 bpl FPairDone
 lda NDir,x
 and #$1c
 sta PlanMin
 ldx #NPCCount-1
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
 jmp FPairSpacing
FPairNext:
 dex
 bpl FPairScan
FPairDone:
 rts
 IF F_MULTI
 IF * > $f460
 ERR
 ENDIF
 ELSE
 IF * > $f607
 ERR
 ENDIF
 ENDIF
