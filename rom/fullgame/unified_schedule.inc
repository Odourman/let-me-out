; Bank 1 replacement scheduler: same ordering, explicit descending ties.
; No extra RIOT RAM; compact first-row ROM table replaces indirect fetch.
 ORG $f100

UnifiedSchedule:
 IF GENERAL && TOP_DOOR
 ; Setup rows below 10 are behind the border dispatcher. A stale
 ; first slot would block every subsequent P1 event in this frame.
 lda #10
 ELSE
 lda #2
 ENDIF
 sta OrderEnd
 lda #0
 sta SortI
 sta Omitted
 sta Eligible
 sta Rendered
 ldx #4
MeasureEligible:
 lda #255
 sta SetupRows,x
 lda Life,x
 beq NextEligible
 inc Omitted
 lda Eligible
 ora UnifiedSchedBits,x
 sta Eligible
 lda Life,x
 bpl DeathCandidate
 lda NDir,x
 lsr
 lsr
 and #3
 tay
 IF EVENTPLAN
 lda NY,x
 clc
 adc UnifiedSchedLast,y
 sta QueueFirst,x
 ENDIF
 lda UnifiedSchedLeading,y
 jmp Candidate
DeathCandidate:
 IF EVENTPLAN
 lda NY,x
 clc
 adc #9
 sta QueueFirst,x
 ENDIF
 lda #1
Candidate:
 clc
 adc NY,x
 sec
 sbc #1
 tay
 lda UnifiedAllowedSetup,y
 sta SetupRows,x
NextEligible:
 dex
 bpl MeasureEligible
 lda #255
 sta SetupRows+5
 ldy AssistObject
 beq PlanKeySlot
 sta SetupRows-1,y
PlanKeySlot:
 lda KeyState
 cmp #1
 bne PlanNext
 inc Omitted
 lda Eligible
 ora #32
 sta Eligible
 lda KeyY
 IF EVENTPLAN
 clc
 adc #7
 sta QueueFirst+5
 lda KeyY
 ENDIF
 tay
 lda UnifiedAllowedSetup,y
 sta SetupRows+5
PlanNext:
 lda #255
 sta MinSetup
 sta Actor
 IF EVENTPLAN
 ; Interval scheduling by earliest finishing feasible event. The actor-end
 ; cache occupies QueueFirst until the complete plan is installed.
 sta TempY
 lda SetupRows+5
 cmp OrderEnd
 bcc EventSkip5
 cmp #255
 beq EventSkip5
 lda QueueFirst+5
 cmp TempY
 bcs EventSkip5
 sta TempY
 lda SetupRows+5
 sta MinSetup
 lda #5
 sta Actor
EventSkip5:
 lda SetupRows+4
 cmp OrderEnd
 bcc EventSkip4
 cmp #255
 beq EventSkip4
 lda QueueFirst+4
 cmp TempY
 bcs EventSkip4
 sta TempY
 lda SetupRows+4
 sta MinSetup
 lda #4
 sta Actor
EventSkip4:
 lda SetupRows+3
 cmp OrderEnd
 bcc EventSkip3
 cmp #255
 beq EventSkip3
 lda QueueFirst+3
 cmp TempY
 bcs EventSkip3
 sta TempY
 lda SetupRows+3
 sta MinSetup
 lda #3
 sta Actor
EventSkip3:
 lda SetupRows+2
 cmp OrderEnd
 bcc EventSkip2
 cmp #255
 beq EventSkip2
 lda QueueFirst+2
 cmp TempY
 bcs EventSkip2
 sta TempY
 lda SetupRows+2
 sta MinSetup
 lda #2
 sta Actor
EventSkip2:
 lda SetupRows+1
 cmp OrderEnd
 bcc EventSkip1
 cmp #255
 beq EventSkip1
 lda QueueFirst+1
 cmp TempY
 bcs EventSkip1
 sta TempY
 lda SetupRows+1
 sta MinSetup
 lda #1
 sta Actor
EventSkip1:
 lda SetupRows+0
 cmp OrderEnd
 bcc EventSkip0
 cmp #255
 beq EventSkip0
 lda QueueFirst+0
 cmp TempY
 bcs EventSkip0
 sta TempY
 lda SetupRows+0
 sta MinSetup
 lda #0
 sta Actor
EventSkip0:
 ELSE
 lda SetupRows+5
 cmp OrderEnd
 bcc UnifiedSkip5
 cmp MinSetup
 bcs UnifiedSkip5
 sta MinSetup
 lda #5
 sta Actor
UnifiedSkip5:
 lda SetupRows+4
 cmp OrderEnd
 bcc UnifiedSkip4
 cmp MinSetup
 bcs UnifiedSkip4
 sta MinSetup
 lda #4
 sta Actor
UnifiedSkip4:
 lda SetupRows+3
 cmp OrderEnd
 bcc UnifiedSkip3
 cmp MinSetup
 bcs UnifiedSkip3
 sta MinSetup
 lda #3
 sta Actor
UnifiedSkip3:
 lda SetupRows+2
 cmp OrderEnd
 bcc UnifiedSkip2
 cmp MinSetup
 bcs UnifiedSkip2
 sta MinSetup
 lda #2
 sta Actor
UnifiedSkip2:
 lda SetupRows+1
 cmp OrderEnd
 bcc UnifiedSkip1
 cmp MinSetup
 bcs UnifiedSkip1
 sta MinSetup
 lda #1
 sta Actor
UnifiedSkip1:
 lda SetupRows+0
 cmp OrderEnd
 bcc UnifiedSkip0
 cmp MinSetup
 bcs UnifiedSkip0
 sta MinSetup
 lda #0
 sta Actor
UnifiedSkip0:
 ENDIF
Planned:
 ldx SortI
 ldy Actor
 bpl UnifiedPlanActor
 IF EVENTPLAN
 jmp EventFinalize
 ELSE
 jmp $ffb6
 ENDIF
UnifiedPlanActor:
 cpy #5
 beq LoadKeyOrigin
 lda NY,y
 jmp StoreOrigin
LoadKeyOrigin:
 lda KeyY
StoreOrigin:
 sta SortJ
 lda MinSetup
 clc
 adc #80
 sta QueueY,x
 lda Rendered
 ora UnifiedSchedBits,y
 sta Rendered
 cpy #5
 beq PlanKey
 lda NX,y
 clc
 adc #3
 sta QueueX,x
 lda #$0e
 sta QueueColor,x
 lda Life,y
 bmi LivePlan
 lda #4
 bne SetShape
LivePlan:
 lda NDir,y
 lsr
 lsr
 and #3
 jmp SetShape
PlanKey:
 lda KeyX
 clc
 adc #3
 sta QueueX,x
 lda #KeyColor
 sta QueueColor,x
 lda #5
SetShape:
 tay
 sec
 lda UnifiedSchedLo,y
 sbc SortJ
 sta QueueLo,x
 sta P1Ptr
 lda UnifiedSchedHi,y
 sbc #0
 sta QueueHi,x
 sta P1Ptr+1
 IF EVENTPLAN
 lda SortJ
 clc
 adc UnifiedSchedLast,y
 sta OrderEnd
 ELSE
 sty TempY
 ; Table is indexed by shape*16 + setupY+1-originY+8.
 lda MinSetup
 sec
 sbc SortJ
 clc
 adc #9
 sta MinSetup
 tya
 asl
 asl
 asl
 asl
 ora MinSetup
 tay
 lda UnifiedFirstRows,y
 sta QueueFirst,x
 ldy TempY
 lda SortJ
 clc
 adc UnifiedSchedLast,y
 sta OrderEnd
 ENDIF
 inc SortI
 jmp PlanNext
 IF EVENTPLAN
EventFinalize:
 ldx SortI
EventFirstLoop:
 dex
 bmi EventDone
 lda QueueLo,x
 sta P1Ptr
 lda QueueHi,x
 sta P1Ptr+1
 ldy QueueY,x
 iny
 lda (P1Ptr),y
 sta QueueFirst,x
 jmp EventFirstLoop
EventDone:
 jmp $ffb6
 ENDIF
 IF * > $f300
 ERR
 ENDIF
 IF ARCADE
 include "arcade_hud_rows012.inc"
 ENDIF
 IF FIVE
 include "five_plan.inc"
 ENDIF
 IF ARCADE
 include "arcade_hud_lives.inc"
 ENDIF
 include "unified_schedule_data.inc"
