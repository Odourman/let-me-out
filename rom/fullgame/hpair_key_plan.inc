; Independently colored horizontal P1 pair: scheduled NPC left, omitted
; visible floor key right. Keep P0 and M0 in the packet. Scope is the
; measured stable wall strip, not a complete R2 solution.
CacheCapPlayer = AssistReturn
PlanHorizontalPair:
 lda #255
 sta HPairSlot
 lda KeyState
 cmp #1
 bne HPairPlanDone
 lda Rendered
 and #32
 bne HPairPlanDone
 lda KeyX
 cmp #124
 bcc HPairPlanDone
 cmp #129
 bcs HPairPlanDone
 sec
 sbc #61
 sta HPairX
 lda KeyY
 cmp #75
 bcc HPairPlanDone
 cmp #95
 bcs HPairPlanDone
 lda Shot
 beq HKeyPosition
 lda BX
 cmp #32
 bcc HPairPlanDone
 lda KeyY
 sec
 sbc #1
 cmp BY
 beq HPairPlanDone
 clc
 adc #10
 cmp BY
 beq HPairPlanDone
HKeyPosition:
 lda KeyY
 clc
 adc #79
 sta HPairY
 jmp HPairFindSlot
HPairPlanDone:
 rts
