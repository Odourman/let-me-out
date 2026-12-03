; D3: identical P0/assist/fine-delay output; page-contained position lookup.
 ORG $f61c
D3PlanFinish:
 ; Default permanent player ownership. P0 assist is only considered if
 ; exactly one P1 slot was selected, so no simultaneous reposition event.
 lda PX
 sta P0InitialX
 ; Stage P0-only color: bit 3 is REFP0; real color restored by video.
 lda #$16
 bit Aim
 bpl D3PlayerPhaseReady
 ora #8
D3PlayerPhaseReady:
 sta P0InitialColor
 sec
 lda #<D3PlayerMaskAddress
 sbc PY
 sta P0Ptr
 lda #>D3PlayerMaskAddress
 sbc #0
 sta P0Ptr+1
 IF F_MULTI
 lda PlanCount
 beq D3PlanSentinel
 jsr FPair
 ENDIF
 lda PlanCount
 cmp #1
 IF F_TAIL
 bne F4TailTest
 ELSE
 bne D3PlanSentinel
 ENDIF
 IF F_HORIZONTAL && F_MULTI=0
 jsr FPair
 ENDIF
 jsr D3AssistPlan
 IF F_TAIL
 jmp D3PlanSentinel
F4TailTest:
 cmp #2
 bcc D3PlanSentinel
 cmp #4
 bcs D3PlanSentinel
 lda Shot
 bne D3PlanSentinel ; multi-event P0 prime assumes no active projectile
 lda INTIM
 cmp #21
 bcc D3PlanSentinel
 jsr D3AssistPlan
 ENDIF
D3PlanSentinel:
 ldy PlanCount
 lda #255
 sta QueueY,y
 lda #0
 sta FineQueue,y
 sta DelayQueue,y
 IF F_TAIL
 sta QueueColor,y ; safe sentinel type
 ENDIF
 ; All candidate bytes are now dead; reuse the candidate list for delay.
 dey
 bmi D3PlanDone
D3PlanPosition:
 ldx QueueX,y
 lda D3PositionTable,x
 tax
 and #$f0
 sta FineQueue,y
 txa
 and #15
 sta DelayQueue,y
 dey
 bpl D3PlanPosition
D3PlanDone:
 IF F_AI
 jmp FPrepBridge
 ELSE
 jmp D3FinalPlanReturn
 ENDIF



 IF * > $f700
 ERR
 ENDIF
