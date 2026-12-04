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

 IF F44=3
; A new neutral Fire press alone gets one update to receive a direction.
; Held Fire, a valid direction or an existing shot never waits.
F44Input:
 bpl F44Held
 jmp F44Release
F44Held:
 lda Shot
 bne F44Commit
 lda Pressed
 bne F44Commit
 lda Dx,x
 ora Dy,x
 bne F44Commit
 lda #2
 sta Pressed
 rts
F44Commit:
 jmp F44CommitFire
 ENDIF
