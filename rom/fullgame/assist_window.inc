ScheduleAssist:
 lda KeyState
 cmp #1
 IF R2_EVENT>=15
 beq AssistFloorSplit
 ELSE
 beq AssistRejectLocal
 ENDIF
 lda #129
 ldx PY
 cpx #61
 bcs AssistLower
 lda #69
 bne AssistSetSplit
AssistLower:
 cpx #135
 bcs AssistSetSplit
 lda #SplitMid
 cpx #107
 bcc AssistSetSplit
 lda #SplitLower
AssistSetSplit:
 sta SplitY
 sec
 sbc #8
 sta SplitLow
 adc #13
 sta SplitHigh
 ldx #4
AssistCheckStrip:
 lda Life,x
 beq AssistContinueLocal
 lda NY,x
 cmp SplitLow
 bcc AssistContinueLocal
 cmp SplitHigh
 bcc AssistRejectLocal
AssistContinueLocal:
 jmp AssistNextStrip
 IF R2_EVENT>=15
AssistRejectLocal = AssistFloorReject
AssistFloorSplit:
 IF R2_EVENT>=16 && CAP_KERNEL=0
 jmp R2FloorAssistGate
 ELSE
 lda #136
 bne AssistSetSplit
 ENDIF
 ELSE
AssistRejectLocal:
 rts
 ENDIF
