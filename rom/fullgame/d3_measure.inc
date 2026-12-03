; D3: exact D2 measurement/reservation, same policy. Bank 1 only.
 include "final_alias.inc"
 include "d3_setup_data.inc"
 ORG $f1b0
D3Plan:
 ldx #NPCCount-1
D3PlanMeasure:
 lda #255
 sta Candidates,x
 lda Life,x
 beq D3PlanMeasureNext
 ldy NY,x
 lda D3SetupTable,y
 sta Candidates,x
D3PlanMeasureNext:
 dex
 bpl D3PlanMeasure
 lda #255
 sta Candidates+5
 IF F_FOUR
 sta Candidates+4 ; reserved old slot, never selectable
 ENDIF
 ; The renderer begins looking at slot 1 even when no first P1 object exists.
 ; Initialize it before sorting; a real second object may overwrite it.
 sta QueueY+1
 ldx FrameClock
 IF F_FAIR
 jsr FFairPriority
 lda PlanMin
 ELSE
 lda D3PriorityTable,x
 and #7
 ENDIF
 sta Priority
 lda KeyState
 cmp #1
 bne D3ReservePriority
 lda D3PriorityTable,x
 bpl D3ReservePriority
 ldy KeyY
 lda D3SetupTable,y
 sta Candidates+5
 lda #5
 sta Priority
D3ReservePriority:
 IF F_THROUGHPUT
 ; Preserve lit key reservation; on selected phases skip the NPC
 ; reservation and greedily pack all remaining intervals.
 lda Priority
 cmp #5
 beq F41ReserveNormal
 ldx FrameClock
 lda D3PriorityTable,x
 and #$40
 bne D3PlanRefineDone
F41ReserveNormal:
 ENDIF
 ldx Priority
 lda Candidates,x
 cmp #255
 beq D3StartSort
 sta ReserveStart
 cpx #5
 beq D3ReserveKeyEnd
 lda NY,x
 clc
 adc #9
 bne D3ReserveEndReady
D3ReserveKeyEnd:
 lda KeyY
 clc
 adc #7
D3ReserveEndReady:
 sta ReserveEnd
 ldx #5
D3ReserveLoop:
 cpx Priority
 beq D3ReserveNext
 lda Candidates,x
 cmp ReserveEnd
 bcs D3ReserveNext
 cpx #5
 beq D3OtherKeyEnd
 lda NY,x
 clc
 adc #9
 bne D3OtherEndReady
D3OtherKeyEnd:
 lda KeyY
 clc
 adc #7
D3OtherEndReady:
 cmp ReserveStart
 bcc D3ReserveNext
 beq D3ReserveNext
 lda #255
 sta Candidates,x
D3ReserveNext:
 dex
 bpl D3ReserveLoop
D3StartSort:
 lda Priority
 cmp #5
 bne D3PlanRefineDone
 IF F_FAIR
 lda PlanMin
 ELSE
 ldx FrameClock
 lda D3PriorityTable,x
 and #7
 ENDIF
 sta Priority
 jmp D3ReservePriority
D3PlanRefineDone:
 lda #0
 sta PlanCount
 sta PlanEnd
 sta ChosenMask
 jmp D3SortNext

 IF * > $f25b
 ERR
 ENDIF
