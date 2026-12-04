FRetry:
 IF F46
 lda Hunt
 beq F46OriginalRetry
 lda Retry
 cmp #2
 bne F46OriginalRetry
 lda INTIM
 cmp #8
 bcs FRetryBoth
 lda #1
 sta Retry
 jmp FRetryContinue
F46OriginalRetry:
 ENDIF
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

 IF F46
; Persist a successful sidestep through one further scheduled opportunity.
F46RememberSide:
 ldy Hunt
 beq F46StoreSide
 ldy Retry
 cpy #3
 beq F46StoreSide
 ora #$80
F46StoreSide:
 sta NDir,x
 rts
 ENDIF
