; Bank 1 plan: second P0 mask after a human-first assist. The two unused
; queue tail bytes are safe because there is no key and at most five slots.
; All five mask origins are independent. No modification of simulation.
 ORG $f300
FivePlanBody:
 lda HPairSlot
 bmi FiveEarlyNo
 lda HPairX
 cmp #6
 beq FiveModeOK
FiveEarlyNo:
 jmp FiveReturn
FiveModeOK:
 lda AssistColor
 cmp #$0e
 bne FivePlanNo
 lda AssistRow
 beq FivePlanNo
 lda Shot
 bne FivePlanNo
 lda KeyState
 and #$7f
 cmp #1
 beq FivePlanNo
 bit $0285
 bmi FivePlanNo
 lda INTIM
 cmp #12
 bcc FivePlanNo
 lda AssistX
 cmp #31
 bcc FivePlanNo
 cmp #36
 bcs FivePlanNo
 clc
 adc #61
 sta SortJ
 ldx HPairSlot
 lda QueueY,x
 cmp AssistRow
 bcc FivePlanNo
 beq FivePlanNo
 sec
 sbc #79
 sta OrderEnd
 lda HPairEnd
 sec
 sbc #89
 sta MinSetup
 ; The P0 primary must not draw before/after this packet while copies
 ; are enabled. Verify its true logical Y before installing anything.
 ldx #4
FivePrimary:
 lda UnifiedSchedBits,x
 cmp AssistObject
 beq FivePrimaryFound
 dex
 bpl FivePrimary
 jmp FiveReturn
FivePrimaryFound:
 lda NY,x
 cmp OrderEnd
 bcc FivePlanNo
 cmp MinSetup
 bcc FivePrimaryOK
 bne FivePlanNo
FivePrimaryOK:
 ldx #4
FiveCandidate:
 lda Life,x
 bpl FiveNext
 lda UnifiedSchedBits,x
 bit Rendered
 bne FiveNext
 lda NX,x
 cmp SortJ
 bne FiveNext
 lda NY,x
 cmp OrderEnd
 bcc FiveNext
 cmp MinSetup
 bcc FiveInstall
 beq FiveInstall
FiveNext:
 dex
 bpl FiveCandidate
FivePlanNo:
 jmp FiveReturn
FiveInstall:
 lda UnifiedSchedBits,x
 ora Rendered
 sta Rendered
 dec Omitted
 lda NDir,x
 lsr
 lsr
 and #3
 tay
 sec
 lda UnifiedSchedLo,y
 sbc NY,x
 sta FivePtr
 lda UnifiedSchedHi,y
 sbc #0
 sta FivePtr+1
 lda #$8e
 sta HPairActor
 jmp FiveReturn
 IF * > $f400
 ERR
 ENDIF
