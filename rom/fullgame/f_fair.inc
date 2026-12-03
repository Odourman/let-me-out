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
 bne FFHasLive
 jmp FFDefault
FFHasLive:
 lda FCountBase,x
 sta PlanEnd
 ldx FrameClock
 lda KeyState
 cmp #1
 beq FFKeyPhase
 jmp FFNormal
FFKeyPhase:
 lda FThird,x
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
 IF * > $f460
 ERR
 ENDIF
