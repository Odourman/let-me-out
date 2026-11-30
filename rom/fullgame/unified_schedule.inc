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
 lda UnifiedSchedLeading,y
 jmp Candidate
DeathCandidate:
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
 tay
 lda UnifiedAllowedSetup,y
 sta SetupRows+5
PlanNext:
 lda #255
 sta MinSetup
 sta Actor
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
Planned:
 ldx SortI
 ldy Actor
 bpl UnifiedPlanActor
 jmp $ffb6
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
 inc SortI
 jmp PlanNext
 IF * > $f400
 ERR
 ENDIF
 IF FIVE
 include "five_plan.inc"
 ENDIF
 include "unified_schedule_data.inc"
