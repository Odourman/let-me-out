 IF AISTALL>=4
RefineCheck:
 cmp RefineFirst,y
 bcc RefineDefault2
 cmp RefineEnd,y
 bcs RefineDefault2
 cmp RefineTurn,y
 txa
 bcs RefineKeep
 eor #1
RefineKeep:
 asl
 sta TryDir
RefineDefault2:
 jmp RefineOriginal
 ELSE
 IF AISTALL>=3
RefineCheck:
 cmp RefineFirst,y
 bcc RefineDefault2
 cmp RefineEnd,y
 bcs RefineDefault2
 cmp RefineTurn,y
 txa
 bcs RefineKeep
 eor #2
RefineKeep:
 jmp BZRetryCheck
RefineDefault2:
 jmp FRetry
 ELSE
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
 ENDIF
 ENDIF
