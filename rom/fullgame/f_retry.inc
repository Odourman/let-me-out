 IF F46
; Same TWO attempt budget as F45. Prefer the side toward the player
; when greedy is obstructed; if already following a wall, turn instead.
FRetry:
 lda Hunt
 beq F46Rotate
 lda PlanOrigin
 IF F_AI_DEPTH
 bne F46Back
 ELSE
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
F46Back:
 IF F_AI_DEPTH
 ; A still holds the consumed marker. First failure restores the
 ; greedy direction; Retry is temporarily marked 3 then decremented
 ; to 2 so the existing success path does not set wall-follow.
 ; Second failure has marker>=8; force final decrement to zero.
 cmp #8
 bcs FAISecondFail
 and #3
 sta TryDir
 asl PlanOrigin
 inc Retry
 bne FAIResume
FAISecondFail:
 dec Retry
FAIResume:
 jmp FRetryContinue
 ELSE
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
 sta TryDir
 jmp FRetryContinue
; A successful fallback retains direction for one further opportunity.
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
