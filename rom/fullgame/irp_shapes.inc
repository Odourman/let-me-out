 ORG $fecb
; Unique shape/gait => NUSIZ copy cannot be legal (FPair requires equality).
; ReserveStart and PlanActor are still scratch; no persistent RAM added.
IRPShapeCheck:
 lda #0
 sta PlanActor
 ldx #3
IRPShapeLoop:
 lda Life,x
 bpl IRPShapeNext
 lda NY,x
 cmp ReserveStart
 bne IRPShapeFail
 lda NDir,x
 and #$1c
 lsr
 lsr
 tay
 lda IRPShapeBits,y
 bit PlanActor
 bne IRPShapeFail
 ora PlanActor
 sta PlanActor
IRPShapeNext:
 dex
 bpl IRPShapeLoop
 ldx PlanMin
 jmp IRPChooseRank
IRPShapeFail:
 jmp IRPUseBase
IRPShapeBits:
 byte 1,2,4,8,16,32,64,128
 IF * > $ff00
 ERR
 ENDIF
