 ; Fair living identity selection. Key lit cadence is unchanged.
 ORG $f400
FFairPriority:
 lda #0
 bit Life+0
 bpl FFMask0
 ora #1
FFMask0:
 bit Life+1
 bpl FFMask1
 ora #2
FFMask1:
 bit Life+2
 bpl FFMask2
 ora #4
FFMask2:
 bit Life+3
 bpl FFMask3
 ora #8
FFMask3:
 bit Life+4
 bpl FFMask4
 ora #16
FFMask4:
 sta PlanMin
 tax
 beq FFDefault
 lda FCountBase,x
 sta PlanEnd
 ldx FrameClock
 lda KeyState
 cmp #1
 bne FFNormal
 lda FThird,x
 bpl FFPhase
FFNormal:
 txa
 cmp #40
 bcc FFMod20
 sbc #40
FFMod20:
 cmp #20
 bcc FFPhase
 sbc #20
FFPhase:
 clc
 adc PlanEnd
 tax
 lda FRank,x
 tax
 lda FRowLo,x
 sta PlanCount
 lda FRowHi,x
 sta PlanEnd
 ldy PlanMin
 lda (PlanCount),y
 sta PlanMin
 ldx FrameClock
 rts
FFDefault:
 ldx FrameClock
 lda D3PriorityTable,x
 and #7
 sta PlanMin
 rts
 IF * > $f460
 ERR
 ENDIF
