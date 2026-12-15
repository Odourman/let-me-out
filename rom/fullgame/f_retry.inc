 IF F46
; Same TWO attempt budget as F45. Prefer the side toward the player
; when greedy is obstructed; if already following a wall, turn instead.
FRetry:
 lda Hunt
 beq F46Rotate
 IF BZ=0
 lda PlanOrigin
 cmp #1
 beq F46Back
 ENDIF
 ldx Actor
 lda NDir,x
 bmi F46Rotate
 lda TryDir
 lsr
 bcs F46Vertical
 lda PY
 cmp NY,x
 lda #1
 bcs F46Side
 lda #3
 bne F46Side
F46Vertical:
 lda PX
 cmp NX,x
 lda #0
 bcs F46Side
 lda #2
 bne F46Side
 IF P15
 ; BZ=4 has no F46Back caller, predecessor branches unconditionally.
 IF B10
P15MovePhase:
B10Mid:
 txa
 and #1
 ora #2
 rts
 ds 1,0
 ELSE
P15MovePhase:
 lda FrameClock
 and #3
 beq XVPatrol ; double step only once per four phases
 rts ; original direction Y untouched => unit step
 ENDIF
 ELSE
F46Back:
 lda TryDir
 clc
 adc #3
 bne F46Side
 ENDIF
F46Rotate:
 lda TryDir
 clc
 adc #1
F46Side:
 and #3
 IF BZ
 jmp BZRetryCheck
 ELSE
 sta TryDir
 jmp FRetryContinue
 ENDIF
; A successful fallback retains direction for one further opportunity.
 IF XV>=2
XVPersist:
 sta Tmp
 lda NDir,x
 and #$20
 asl
 asl
 ora Tmp
 jmp F46StoreSide
 IF XV>=5
XVPatrol:
 tya
 ora #4
 tay
 rts
 ENDIF
 ENDIF
 ELSE
FRetry:
 lda PlanOrigin
 cmp #1
 beq FRetryFirst
 cmp #2
 beq FRetryBoth
 lda TryDir
 clc
 adc #1
 bne FRetryStore
FRetryFirst:
 inc PlanOrigin
 lda TryDir
 clc
 adc #3
 bne FRetryStore
FRetryBoth:
 lda TryDir
 clc
 adc #2
FRetryStore:
 and #3
 sta TryDir
 jmp FRetryContinue
 ENDIF
