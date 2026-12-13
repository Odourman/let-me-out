; Narrow variant: intervene only after horizontal approach has already
; occurred, or while continuing the same vertical heading inside an existing
; band overlap. No persistent state allocation; prior NDir is authoritative.
StallProgress:
 lda NDir,x
 lsr
 bcc StallEnter
 lda PlanOrigin
 and #12
 beq StallKeep
 lda NDir,x
 eor TryDir
 and #3
 bne StallKeep
StallEnter:
 jmp BZChooseEnd
StallKeep:
 jmp BZChooseOriginal
