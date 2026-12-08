 ORG $f8fb
; Two living IDs only, no dying actors. Compare near membership once each.
IRPWeightCompare:
 lda IRPRank,x
 tax
 jsr IRPNear
 lda #0
 rol
 sta PlanActor
 ldx PlanMin
 lda IRPRank+16,x
 tax
 jsr IRPNear
 lda #0
 rol
 cmp PlanActor
 beq IRPWeightEqual
 jmp IRPWeightPick
IRPWeightEqual:
 ldy FrameClock
 jmp IRPUseRank4
 IF * > $f924
 ERR
 ENDIF
