 ; Reclaim only old unreachable bank-2 planner F690..F7FF.
 ; Retain old setup and position data, all active sound/collision tables.
 include "final_alias.inc"
 ORG $f690
Plan:
 ; The frozen D3 never enters this old bank-2 planner. Fail-safe return.
 jmp FinalPlanReturn
; No extra retry, no altered displacement. Evaluate two already-existing
; forward attempts against all remaining nonzero render bands. Timer gate
; limits extra overscan work; baseline is used when budget or geometry fails.
FChoose:
 lda #0
 sta PlanOrigin
 lda #2
 sta Retry
 lda Hunt
 bne FGuard558
 jmp FAIDone
FGuard558:
 ldx Actor
 lda NDir,x
 bpl FGuard594
 jmp FAIDone
FGuard594:
 lda TIMINT
 bpl FGuard619
 jmp FAIDone
FGuard619:
 lda INTIM
 cmp #21
 bcs FGuard652
 jmp FAIDone
FGuard652:
 ; The player must be distant in both axes; never trade away close contact.
 lda PX
 sec
 sbc NX,x
 bcc FLeft
 cmp #12
 bcs FGuard784
 jmp FAIDone
FGuard784:
 lda #0
 beq FHReady
FLeft:
 eor #255
 adc #1
 cmp #12
 bcs FGuard852
 jmp FAIDone
FGuard852:
 lda #2
FHReady:
 sta $ed
 lda PY
 sec
 sbc NY,x
 bcc FUp
 cmp #12
 bcs FGuard932
 jmp FAIDone
FGuard932:
 ldy #1
 bne FVReady
FUp:
 eor #255
 adc #1
 cmp #12
 bcs FGuard998
 jmp FAIDone
FGuard998:
 ldy #3
FVReady:
 sty $ee
 ; The alternative must be the baseline's second clockwise attempt,
 ; and also advance toward the player along the other axis.
 lda TryDir
 clc
 adc #1
 and #3
 sta $de
 cmp $ed
 beq FTwoForward
 cmp $ee
 beq FGuard1242
 jmp FAIDone
FGuard1242:
FTwoForward:
 lda TryDir
 cmp $ed
 beq FScore
 cmp $ee
 beq FGuard1310
 jmp FAIDone
FGuard1310:
FScore:
 jsr AggressiveStride
 lda NY,x
 clc
 adc CardinalY,y
 cmp #8
 bcc FAIDone
 cmp #160
 bcs FAIDone
 tay
 lda SetupTable,y
 sta Tmp
 tya
 clc
 adc #9
 sta Tile
 ldy NY,x
 lda SetupTable,y
 sta TX
 tya
 clc
 adc #9
 sta TY
 lda #0
 sta Sound
 ldx #4
FPeer:
 cpx Actor
 beq FPeerNext
 lda Life,x
 beq FPeerNext
 ldy NY,x
 lda SetupTable,y
 sta $dc
 tya
 clc
 adc #9
 sta $ef
 ; Conflict iff peer setup < our end and our setup < peer end.
 lda $dc
 cmp TY
 bcs FNewConflict
 lda TX
 cmp $ef
 bcs FNewConflict
 dec Sound
FNewConflict:
 lda $dc
 cmp Tile
 bcs FPeerNext
 lda Tmp
 cmp $ef
 bcs FPeerNext
 inc Sound
FPeerNext:
 dex
 bpl FPeer
 lda Sound
 beq FAIDone
 bmi FPreferVertical
 lda $ed
 bpl FPrefer
FPreferVertical:
 lda $ee
FPrefer:
 cmp $de
 bne FAIDone
 sta TryDir
 lda #1
 sta PlanOrigin
FAIDone:
 jmp TryMove
FRetry:
 lda PlanOrigin
 beq FRetryNormal
 cmp #1
 bne FRetryBoth
 ; First reordered attempt failed. Try the original primary now.
 inc PlanOrigin
 lda TryDir
 clc
 adc #3
 bne FRetryStore
FRetryBoth:
 ; Both original attempts failed. Preserve the baseline blocked heading.
 lda TryDir
 clc
 adc #2
 bne FRetryStore
FRetryNormal:
 lda TryDir
 clc
 adc #1
FRetryStore:
 and #3
 sta TryDir
 jmp FRetryContinue
 IF * > $f800
 ERR
 ENDIF
 include "final_setup_table.inc"
 include "final_pos_low.inc"
