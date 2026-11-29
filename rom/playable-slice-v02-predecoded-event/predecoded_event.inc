; Use only scratch whose planning life ended, and only when assist/cap are idle.
R2PlayerRows = SetupRows
R2Start = SetupRows+5
R2SMPtr = SortJ
R2End = MinSetup
R2ShotIndex = Eligible
R2SMRows0 = AssistX
R2SMRows1 = AssistPtr
R2SMRows2 = AssistPtr+1
R2SMRows3 = AssistColor
R2SMRows4 = AssistQueue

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
 ora AssistRow
 bne R2EarlyReturn
 lda Life+3
 bpl R2EarlyReturn
 lda KeyY
 IF R2_EVENT=7 || R2_EVENT=10
 cmp #118
 bne R2EarlyReturn
 ELSE
 IF R2_EVENT=8
 cmp #142
 bne R2EarlyReturn
 ELSE
 IF R2_EVENT>=9
 cmp #153
 bne R2EarlyReturn
 ELSE
 cmp #145
 bcc R2EarlyReturn
 cmp #162
 bcs R2EarlyReturn
 ENDIF
 ENDIF
 ENDIF
 lda KeyX
 cmp #85
 IF R2_EVENT=11
 beq R2KeyXAccepted
 cmp #88
 ENDIF
 bne R2EarlyReturn
R2KeyXAccepted:
 lda NX+3
 cmp #59
 bne R2EarlyReturn
 lda QueueY+4
 bne R2EarlyReturn
 IF R2_EVENT>=9
 lda NY+3
 IF R2_EVENT=10
 cmp #114
 ELSE
 cmp #149
 ENDIF
 bne R2EarlyReturn
 ELSE
 lda Shot
 bne R2EarlyReturn
 ENDIF
 lda KeyY
 clc
 adc #81
 cmp QueueY+3
 bcc R2EarlyReturn
 beq R2EarlyReturn
 IF R2_EVENT<9
 sec
 sbc #85
 cmp NY+3
 bcc R2EarlyReturn
 lda KeyY
 clc
 adc #81
 ENDIF
 sta QueueY+4
 sta R2Start
 tay
 IF R2_EVENT>=9
 clc
 ENDIF
 adc #5
 sta R2End
 lda #0
 sta QueueX+4
 sta QueueY+5
 ldx #0
R2PlayerLoop:
 lda (P0Ptr),y
 sta R2PlayerRows,x
 iny
 inx
 cpx #5
 bne R2PlayerLoop
 sec
 lda #<(Mask2-80)
 sbc NY+3
 sta R2SMPtr
 lda #>(Mask2-80)
 sbc #0
 sta R2SMPtr+1
 ldy R2Start
 lda (R2SMPtr),y
 lsr
 sta R2SMRows0
 iny
 lda (R2SMPtr),y
 lsr
 sta R2SMRows1
 iny
 lda (R2SMPtr),y
 lsr
 sta R2SMRows2
 iny
 lda (R2SMPtr),y
 lsr
 sta R2SMRows3
 iny
 lda (R2SMPtr),y
 lsr
 sta R2SMRows4
 IF R2_EVENT=11
 lda #0
 sta R2SMPtr
 lda KeyX
 eor #$a2
 sta R2SMPtr+1
 ENDIF
 IF R2_EVENT=9 || R2_EVENT=10
 lda BLine
 sec
 sbc R2Start
 cmp #5
 bcc R2ShotReady
 lda #5
R2ShotReady:
 sta R2ShotIndex
 ENDIF
R2Ready:
 jmp SelectDoorKernel
