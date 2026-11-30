; The frame planner is complete. Use scratch and unused queue slot six.
R2PlayerRows = SetupRows
R2Start = SetupRows+5
R2SMPtr = SortJ
R2SMRows0 = QueueX+6
R2SMRows1 = QueueLo+6
R2SMRows2 = QueueHi+6
R2SMRows3 = QueueColor+6
R2SMRows4 = QueueFirst+6
R2EarlyReturn:
 jmp SelectDoorKernel
PrepareR2Event:
 lda #0
 sta R2Start
 lda KeyState
 cmp #1
 bne R2EarlyReturn
 lda FrameClock
 cmp #BLINK_ON
 bcs R2EarlyReturn
 lda CapStart
 bne R2EarlyReturn
 lda NX+3
 cmp #52
 bcc R2LowSM
 cmp #58
 bcc R2MidSM
 sbc #58
 bcs R2SMOffset
R2MidSM:
 sbc #51
 bcs R2SMOffset
R2LowSM:
 sec
 sbc #46
 bcc R2EarlyReturn
R2SMOffset:
 cmp #6
 bcs R2EarlyReturn
 sta TempY
 lda KeyY
 clc
 adc #81
 sta MinSetup
 tay
 ldx #0
 IF R2_EVENT=17
 lda AssistRow
 bne R2SkipPlayer
 ENDIF
R2PlayerLoop:
 IF R2_EVENT=17
 lda (P0Ptr),y
 ELSE
 lda AssistRow
 beq R2ReadPrimary
 lda (AssistPtr),y
 jmp R2StorePlayer
R2ReadPrimary:
 lda (P0Ptr),y
R2StorePlayer:
 ENDIF
 sta R2PlayerRows,x
 iny
 inx
 cpx #5
 bne R2PlayerLoop
R2SkipPlayer:
 sec
 lda #<(Mask2-80)
 sbc NY+3
 sta R2SMPtr
 lda #>(Mask2-80)
 sbc #0
 sta R2SMPtr+1
 ldy MinSetup
 jsr R2ReadSM
 sta R2SMRows0
 jsr R2ReadSM
 sta R2SMRows1
 jsr R2ReadSM
 sta R2SMRows2
 jsr R2ReadSM
 sta R2SMRows3
 jsr R2ReadSM
 sta R2SMRows4
 jmp R2PlanSwitch

R2ReadSM:
 lda (R2SMPtr),y
 iny
 ldx TempY
 beq R2SMByte
R2ShiftSM:
 lsr
 bcs R2ClipReject
 dex
 bne R2ShiftSM
R2SMByte:
 rts
R2ClipReject:
 ; Abort the enclosing preparation, restoring its caller's stack.
 pla
 pla
 jmp R2EarlyReturn
