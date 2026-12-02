; Keep the lit key reservation, then reserve a nonconflicting rotating NPC.
; All conflicts with the key have already been excluded by ReserveLoop.
; No new RAM, no stack frame, no changes to priority when no key is lit.
PlanRefine:
 lda Priority
 cmp #5
 bne PlanRefineDone
 ldx FrameClock
 lda PriorityTable,x
 and #7
 sta Priority
 jmp ReservePriority
PlanRefineDone:
 lda #0
 sta PlanCount
 jmp StartSortReady
 IF * > $fa90
 ERR
 ENDIF
