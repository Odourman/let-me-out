 ORG $f3a0
FFNormal:
 txa
 cmp #40
 bcc FFMod20
 sbc #40
FFMod20:
 cmp #20
 bcs FFSub20
 jmp FFPhase
FFSub20:
 sbc #20
 jmp FFPhase
FFDefault:
 ldx FrameClock
 lda D3PriorityTable,x
 and #7
 sta PlanMin
 rts
 IF * > $f3c6
 ERR
 ENDIF
