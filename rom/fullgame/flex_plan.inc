 IF ARCADE
 ORG $fc6e
 ELSE
 ORG $f96e
 ENDIF
FlexCandidate:
 lda Shot
 bne FlexReject
 lda KeyState
 and #$7f
 cmp #1
 beq FlexReject
 lda HPairActor
 cmp #5
 beq FlexReject
 lda HPairX
 cmp #143
 bcs FlexReject
 lda HPairX
 sec
 sbc QueueX,x
 cmp #48
 bcc FlexReject
 cmp #73
 bcs FlexReject
 lda INTIM
 cmp #22
 bcc FlexReject
 ; The required carry of both P1 reads must be constant over packet.
 lda QueueY,x
 clc
 adc #10
 cmp TY
 bcs FlexEndCheck
 lda TY
FlexEndCheck:
 sta MinSetup
 lda QueueY,x
 clc
 adc #1
 sta SortJ
 lda QueueLo,x
 sta Tile
 jsr FlexCarry
 bcc FlexReject
 lda QueueX,x
 sec
 sbc #58
 bcc FlexReject
 cmp #25
 bcs FlexReject
 tay
 lda FlexCycles,y
 bmi FlexReject
 sec
 sbc HPairPtr
 bcc FlexReject
 cmp #1
 beq FlexReject
 tay
 lda FlexLeftLo,y
 sta TriplePtr
 lda FlexLeftHi,y
 sta TriplePtr+1
 jmp FlexRightPlan
FlexReject:
 jmp UnifiedSlot
; Carry set if crossing state constant across band, in HPairPtr.
FlexCarry:
 lda Tile
 clc
 adc SortJ
 lda #0
 adc #0
 sta HPairPtr
 lda Tile
 clc
 adc MinSetup
 lda #0
 adc #0
 cmp HPairPtr
 bne FlexCarryReject
 sec
 rts
FlexCarryReject:
 clc
 rts
 IF ARCADE
 IF * > $fd00
 ERR
 ENDIF
 ELSE
 IF * > $fa00
 ERR
 ENDIF
 ENDIF
