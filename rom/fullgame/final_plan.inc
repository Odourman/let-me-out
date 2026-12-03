; Bank 2 planner, video pointers generated from native symbols.
 include "final_alias.inc"
 ORG $f690
; Construct all candidate bands, reserve a rotating priority actor or the
; lit key, and then choose nonoverlapping slots in ascending setup order.
Plan:
 ldx #4
PlanMeasure:
 lda #255
 sta Candidates,x
 lda Life,x
 beq PlanMeasureNext
 ldy NY,x
 lda SetupTable,y
 sta Candidates,x
PlanMeasureNext:
 dex
 bpl PlanMeasure
 lda #255
 sta Candidates+5
 IF CURVE_AUDIO
 ; The renderer begins looking at slot 1 even when no first P1 object exists.
 ; Initialize it before sorting; a real second object may overwrite it.
 sta QueueY+1
 ENDIF
HealthPriorityStart:
 IF HealthPriorityStart != $f6aa
 ERR
 ENDIF
 sta $fff7
 jmp HealthPriorityDone
 nop
 nop
 nop
HealthPriorityDone:
 lda KeyState
 cmp #1
 bne ReservePriority
 IF POLISH
 lda PriorityTable,x
 bpl ReservePriority
 ELSE
 lda BlinkTable,x
 beq ReservePriority
 ENDIF
 ldy KeyY
 lda SetupTable,y
 sta Candidates+5
 lda #5
 sta Priority
ReservePriority:
 ldx Priority
 lda Candidates,x
 cmp #255
 beq StartSort
 sta ReserveStart
 cpx #5
 beq ReserveKeyEnd
 lda NY,x
 clc
 adc #9
 bne ReserveEndReady
ReserveKeyEnd:
 lda KeyY
 clc
 adc #7
ReserveEndReady:
 sta ReserveEnd
 ldx #5
ReserveLoop:
 cpx Priority
 beq ReserveNext
 lda Candidates,x
 cmp ReserveEnd
 bcs ReserveNext
 cpx #5
 beq OtherKeyEnd
 lda NY,x
 clc
 adc #9
 bne OtherEndReady
OtherKeyEnd:
 lda KeyY
 clc
 adc #7
OtherEndReady:
 cmp ReserveStart
 bcc ReserveNext
 beq ReserveNext
 lda #255
 sta Candidates,x
ReserveNext:
 dex
 bpl ReserveLoop
StartSort:
 IF DUAL_PRIORITY
 jmp PlanRefine
 nop
 ELSE
 lda #0
 sta PlanCount
 ENDIF
StartSortReady:
 sta PlanEnd
 sta ChosenMask
SortNext:
 lda #255
 sta PlanMin
 sta PlanActor
 ldx #5
SortScan:
 lda Candidates,x
 cmp PlanEnd
 bcc SortSkip
 cmp PlanMin
 bcs SortSkip
 sta PlanMin
 stx PlanActor
SortSkip:
 dex
 bpl SortScan
 ldx PlanActor
 bmi PlanFinish
 lda #255
 sta Candidates,x
 lda ActorBits,x
 ora ChosenMask
 sta ChosenMask
 ldy PlanCount
 lda PlanMin
 sta QueueY,y
 cpx #5
 beq SortKey
 lda NY,x
 sta PlanOrigin
 lda NX,x
 sta QueueX,y
 lda #$0e
 sta QueueColor,y
 lda Life,x
 bmi SortLive
 IF POLISH
 cmp #13
 bcc SortDeathLate
 lda #10
 bne SortShape
SortDeathLate:
 ENDIF
 lda #4
 bne SortShape
SortLive:
 lda NDir,x
 lsr
 lsr
 IF POLISH
 and #7
 cmp #4
 bcc SortShape
 adc #1
 ELSE
 and #3
 ENDIF
 bpl SortShape
SortKey:
 lda KeyY
 sta PlanOrigin
 lda KeyX
 sta QueueX,y
 lda #$1a
 sta QueueColor,y
 lda #5
SortShape:
 tax
 sec
 lda ShapeLo,x
 sbc PlanOrigin
 sta QueueLo,y
 lda ShapeHi,x
 sbc #0
 sta QueueHi,y
 lda PlanOrigin
 clc
 adc ShapeEnd,x
 sta PlanEnd
 inc PlanCount
 jmp SortNext
PlanFinish:
 ; Default permanent player ownership. P0 assist is only considered if
 ; exactly one P1 slot was selected, so no simultaneous reposition event.
 lda PX
 sta P0InitialX
 IF PLAYER_WALK
 ; Stage P0-only color: bit 3 is REFP0; real color restored by video.
 lda #$16
 bit Aim
 bpl PlayerPhaseReady
 ora #8
PlayerPhaseReady:
 ELSE
 lda #$1e
 ENDIF
 sta P0InitialColor
 sec
 lda #<PlayerMaskAddress
 sbc PY
 sta P0Ptr
 lda #>PlayerMaskAddress
 sbc #0
 sta P0Ptr+1
 lda PlanCount
 cmp #1
 bne PlanSentinel
 jsr AssistPlan
PlanSentinel:
 ldy PlanCount
 lda #255
 sta QueueY,y
 lda #0
 sta FineQueue,y
 sta DelayQueue,y
 ; All candidate bytes are now dead; reuse the candidate list for delay.
 dey
 bmi PlanDone
PlanPosition:
 IF FINAL_ARCADE
 lda QueueX,y
 cmp #80
 bcs PlanXHigh
 tax
 lda PositionLow,x
 jmp PlanXReady
PlanXHigh:
 sbc #80
 tax
 lda PositionHigh,x
PlanXReady:
 tax
 and #$f0
 sta FineQueue,y
 txa
 and #15
 sta DelayQueue,y
 ELSE
 lda QueueX,y
 clc
 adc #3
 ldx #0
 sec
PlanCoarse:
 sbc #15
 bcc PlanCoarseDone
 inx
 bne PlanCoarse
PlanCoarseDone:
 eor #7
 IF FINAL_GAME
 ; Late c74 motion is 0..15 pixels left of coarse reset. Select the
 ; next coarse bucket when the normal fine movement would move right.
 and #15
 cmp #8
 bcc PlanLateLast
 inx
 sec
 sbc #1
PlanLateLast:
 cpx #10
 bne PlanLateEncode
 ; Final coarse bucket uses c71 rather than c72, i.e. 3px earlier.
 sec
 sbc #3
PlanLateEncode:
 eor #8
 ELSE
 cpx #10
 bne PlanMotionReady
 sec
 sbc #6
 ENDIF
PlanMotionReady:
 asl
 asl
 asl
 asl
 sta FineQueue,y
 txa
 sta DelayQueue,y
 ENDIF
 dey
 bpl PlanPosition
PlanDone:
 jmp FinalPlanReturn


 IF * > $f900
 ERR
 ENDIF
 include "final_setup_table.inc"
 IF FINAL_ARCADE
 include "final_pos_low.inc"
 ENDIF
