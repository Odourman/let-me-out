 IF HKEY
 include "hpair_key_plan.inc"
 ELSE
; Different-shape horizontal pair. Search omitted live right-hand actor
; only in the long stable wall band. No simulation writes. This is a
; bounded experiment, not a five-object acceptance result.
CacheCapPlayer = AssistReturn
PlanHorizontalPair:
 lda #255
 sta HPairSlot
 lda Omitted
 cmp SortI
 beq HPairPlanDone
 lda KeyState
 and #$7f
 cmp #1
 beq HPairPlanDone
 lda Shot
 bne HPairPlanDone
 ldy #4
HPairFindActor:
 lda Life,y
 bpl HPairNextActor
 lda ObjectBit,y
 bit Rendered
 bne HPairNextActor
 lda NX,y
 IF HRETRIG
 cmp #133
 bne HPairNextActor
 sec
 sbc #60
 ELSE
 cmp #100
 bcc HPairNextActor
 cmp #113
 bcs HPairNextActor
 sec
 sbc #61
 ENDIF
 sta HPairX
 lda NY,y
 cmp #75
 bcc HPairNextActor
 cmp #95
 bcs HPairNextActor
 clc
 adc #79
 sta HPairY
 sty HPairActor
 jmp HPairFindSlot
HPairNextActor:
 dey
 bpl HPairFindActor
HPairPlanDone:
 rts
 ENDIF
