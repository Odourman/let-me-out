; D3: fixed descending min selection, skips sentinel before lower bound.
 ORG $f4e0
D3SortNext:
 lda #255
 sta PlanMin
 ldx #255
; Fixed six-way selection. Strict less-than and descending scan order retain D2 ties.
; Test current minimum first so already chosen/invalid $ff slots cost nine cycles.
 lda Candidates+5
 cmp PlanMin
 bcs D3ScanSkip5
 cmp PlanEnd
 bcc D3ScanSkip5
 sta PlanMin
 ldx #5
D3ScanSkip5:
 IF F_FOUR=0
 lda Candidates+4
 cmp PlanMin
 bcs D3ScanSkip4
 cmp PlanEnd
 bcc D3ScanSkip4
 sta PlanMin
 ldx #4
D3ScanSkip4:
 ENDIF
 lda Candidates+3
 cmp PlanMin
 bcs D3ScanSkip3
 cmp PlanEnd
 bcc D3ScanSkip3
 sta PlanMin
 ldx #3
D3ScanSkip3:
 lda Candidates+2
 cmp PlanMin
 bcs D3ScanSkip2
 cmp PlanEnd
 bcc D3ScanSkip2
 sta PlanMin
 ldx #2
D3ScanSkip2:
 lda Candidates+1
 cmp PlanMin
 bcs D3ScanSkip1
 cmp PlanEnd
 bcc D3ScanSkip1
 sta PlanMin
 ldx #1
D3ScanSkip1:
 lda Candidates+0
 cmp PlanMin
 bcs D3ScanSkip0
 cmp PlanEnd
 bcc D3ScanSkip0
 sta PlanMin
 ldx #0
D3ScanSkip0:
 cpx #255
 bne D3SortSelected
 jmp D3PlanFinish
D3SortSelected:
 lda #255
 sta Candidates,x
 lda D3ActorBits,x
 ora ChosenMask
 sta ChosenMask
 ldy PlanCount
 lda PlanMin
 sta QueueY,y
 cpx #5
 beq D3SortKey
 lda NY,x
 sta PlanOrigin
 lda NX,x
 sta QueueX,y
 lda #$0e
 sta QueueColor,y
 lda Life,x
 bmi D3SortLive
 IF F45
 lda #$4e ; identical actual red to P0 ($46 staged | 8)
 sta QueueColor,y
 lda Life,x
 ENDIF
 cmp #13
 bcc D3SortDeathLate
 lda #10
 bne D3SortShape
D3SortDeathLate:
 lda #4
 bne D3SortShape
D3SortLive:
 lda NDir,x
 lsr
 lsr
 and #7
 cmp #4
 bcc D3SortShape
 adc #1
 bpl D3SortShape
D3SortKey:
 lda KeyY
 sta PlanOrigin
 lda KeyX
 sta QueueX,y
 lda #$1a
 sta QueueColor,y
 lda #5
D3SortShape:
 tax
 sec
 lda D3ShapeLo,x
 sbc PlanOrigin
 sta QueueLo,y
 lda D3ShapeHi,x
 sbc #0
 sta QueueHi,y
 lda PlanOrigin
 clc
 adc D3ShapeEnd,x
 sta PlanEnd
 inc PlanCount
 jmp D3SortNext

 IF * > $f607
 ERR
 ENDIF
