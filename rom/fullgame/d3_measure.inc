; D3: exact D2 measurement/reservation, same policy. Bank 1 only.
 include "final_alias.inc"
 IF F_MISS
 ; Reuse reserved fifth coordinate byte as non-actor render history.
 ; InitRoom zeroes it; all four actor loops exclude it. No Life+4 reuse.
LastDrawn=NX+4
 ORG $f0d9
F41MissPriority:
 lda D3PriorityTable,x
 and #3
 tax
 ldy #4
F41MissScan:
 lda Life,x
 bpl F41MissNext
 lda D3ActorBits,x
 bit LastDrawn
 beq F41MissFound
F41MissNext:
 inx
 txa
 and #3
 tax
 dey
 bne F41MissScan
F41MissFound:
 txa
 ldx FrameClock
 rts
 IF * > $f100
 ERR
 ENDIF
 ENDIF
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
 IF IRP
 ; The key override is decided BEFORE running live priority. Never call it twice.
 IF IRP>=5
 ; Exact no-key path cycle count: fall through directly after JSR/STA.
 lda KeyState
 cmp #1
 bne IRPStandard
 lda D3PriorityTable,x
 bmi IRPKey
 jmp IRPKeyOff
IRPKey:
 jmp IRPKeyReserve
 ORG $f1e4
IRPStandard:
 jsr F41MissPriority
 sta Priority
 ELSE
 lda KeyState
 cmp #1
 bne IRPStandard
 lda D3PriorityTable,x
 bmi IRPKey
 IF IRP>=2
 jmp IRPKeyOff
 ENDIF
IRPStandard:
 jsr F41MissPriority
 sta Priority
 bpl D3ReservePriority
IRPKey:
 jmp IRPKeyReserve
 ORG $f1e9
 ENDIF
 ELSE
 IF F_FAIR
 jsr FFairPriority
 lda PlanMin
 ELSE
 IF F_MISS
 jsr F41MissPriority
 ELSE
 lda D3PriorityTable,x
 and #7
 ENDIF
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
 ENDIF
D3ReservePriority:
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
 IF IRP
 jmp IRPPostKey
 ORG $f23e
 ELSE
 IF F_FAIR
 lda PlanMin
 ELSE
 ldx FrameClock
 IF F_MISS
 jsr F41MissPriority
 ELSE
 lda D3PriorityTable,x
 and #7
 ENDIF
 ENDIF
 sta Priority
 jmp D3ReservePriority
 ENDIF
D3PlanRefineDone:
 IF IRP=2
 jmp IRPInitSort
 ORG $f249
 ELSE
 lda #0
 sta PlanCount
 sta PlanEnd
 sta ChosenMask
 jmp D3SortNext
 ENDIF

 IF * > $f25b
 ERR
 ENDIF

 IF F47
 ORG $f249
F47HudLow:
 txa
 and #15
 sta HudD4
 txa
 lsr
 lsr
 lsr
 lsr
 sta HudD3
 jmp HudLives
 IF * > $f25b
 ERR
 ENDIF
 ENDIF
