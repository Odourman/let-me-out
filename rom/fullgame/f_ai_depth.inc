; C9 one bounded MAIN XV constrained pursuit experiment.
; All intervals are half-open. Compare V-H per individual, then separate
; peer sum and floor-key thresholds; never cancel opposing components.
; TX/TY and Tmp/Tile are H/V interval pairs. d9-da-db/de are dead
; planner temporaries; Actor and Retry are assigned by renderer after return.
 include "final_alias.inc"
 ORG $f690
Plan:
 jmp FinalPlanReturn
FPrep:
 lda PlanOrigin
 beq FPrepDone
 lda #0
 sta PlanOrigin
 ldy $ee
 jmp FPStride
FPrepDone:
 jmp F466PreShot
FPStride:
 ; Exact stride at the following logic FrameClock+1, including 60.
 lda CapStart
 cmp #4
 bcc FOuterStride
 cmp #8
 bcs FOuterStride
 ; FrameClock even => next odd => 3-pixel; odd => next even => 2.
 ldx FrameClock
 txa
 and #1
 beq FMediumTriple
 tya
 ora #4
 bne FStrideReady
FMediumTriple:
 tya
 ora #8
 bne FStrideReady
FOuterStride:
 ldx FrameClock
 inx
 lda FinalModLow,x
 cmp #$40
 lda #0
 rol
 tax
 lda CapStart
 cmp #8
 txa
 rol
 tax
 tya
 ora CurveOffsets,x
FStrideReady:
 tay
 ldx Quota
 lda NY,x
 clc
 adc CardinalY,y
 cmp #8
 bcc FPrepDone
 cmp #160
 bcs FPrepDone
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
 sta $de ; accumulated V-H peer delta
 sta Retry ; separate V-H key delta
 lda KeyState
 cmp #1
 bne FPPeerInit
 ldy KeyY
 lda SetupTable,y
 sta $d9
 tya
 clc
 adc #7
 sta $da
 jsr FPDepthPair
 sta Retry
FPPeerInit:
 ldx #NPCCount-1
FPeer:
 cpx Quota
 beq FPeerNext
 lda Life,x
 cmp #2
 bcc FPeerNext
 ldy NY,x
 lda SetupTable,y
 sta $d9
 tya
 clc
 adc #9
 sta $da
 jsr FPDepthPair
 beq FPeerNext
 sta $db
 lda $de
 beq FPeerAdd
 eor $db
 bmi FPAbort ; an individual component would worsen
 lda $de
FPeerAdd:
 clc
 adc $db
 sta $de
FPeerNext:
 dex
 bpl FPeer
 lda Retry
 beq FPTestPeer
 lda $de
 beq FPTestKey
 eor Retry
 bmi FPAbort ; key and peers must agree when both nonzero
FPTestPeer:
 lda $de
 cmp #2
 bcc FPTestKey
 cmp #$ff
 bne FPPrefer
FPTestKey:
 lda Retry
 cmp #2
 bcc FPAbort
 cmp #$ff
 beq FPAbort
FPPrefer:
 cmp #$80
 bcs FPreferVertical
 lda $ed
 bpl FEncode
FPreferVertical:
 lda $ee
FEncode:
 ldx Quota
 ora FToken,x
 sta PlanOrigin
FPAbort:
 jmp FPrepDone
; Evaluate two actor intervals against the same peer/key interval.
; Actor is dead until NextSlot initialization; X (peer index) is preserved.
FPDepthPair:
 ldy #0
 jsr FPDepth
 sta Actor
 ldy #2
 jsr FPDepth
 sec
 sbc Actor
 rts
FPDepth:
 lda $da
 cmp TY,y
 bcc FPMinEnd
 lda TY,y
FPMinEnd:
 sta $db
 lda $d9
 cmp TX,y
 bcs FPMaxStart
 lda TX,y
FPMaxStart:
 eor #$ff
 sec
 adc $db
 bcs FPDepthReturn
 lda #0
FPDepthReturn:
 rts
FToken:
 byte $80,$90,$a0,$b0,$c0
FTokenLow:
 byte $00,$10,$20,$30,$40
 IF F43
FireX:
 byte 3,6,6,3,0,0,0,0,7,7,7,7,3,6,6,3
FireY:
 byte 4,0,8,2,2,0,8,2,2,0,8,2,4,0,8,2
 ENDIF
 IF F43_DDR
InputPortsAndRandom:
 lda #0
 sta $0281 ; RIOT port A all inputs
 sta $0283 ; RIOT port B all inputs
 jmp Random
 ENDIF
 IF F463 && F464=0
; Y is BY+3 (modulo 256). If (BY+3-NY)&255 >=15 then none of
; the four possible points can hit that actor on Y, regardless of X.
F463Prefix:
 tya
 sec
 sbc NY,x
 cmp #15
 bcc F463PrefixFound
F463PrefixNext:
 dex
 bpl F463Prefix
 stx MapSavedY ; $ff = no target for this trajectory
 rts
F463PrefixFound:
 jmp F463PrefixX
 ENDIF
 IF * > $f800
 ERR
 ENDIF
 include "final_setup_table.inc"
 ORG $f8b0
FChoose:
 lda #2
 sta Retry
 lda PlanOrigin
 beq FChooseDone
 and #$f0
 ldx Actor
 cmp FToken,x
 bne FChooseClear
 lda PlanOrigin
 and #3
 tay
 eor TryDir
 lsr
 bcc FChooseClear ; only the other forward axis; guard preserved signs
 lda TryDir
 ora #4
 sta PlanOrigin
 sty TryDir
 bpl FChooseDone
FChooseClear:
 lda #0
 sta PlanOrigin
FChooseDone:
 IF F465
 jmp F465PrepareStride
 ELSE
 jmp TryMove
 ENDIF
 IF F44
; Bank2 F8B0..F8FF tail: simulation-only, never entered by FChoose.
F44DoubleStep:
 jsr F44ShotSubstep
 lda Shot
 bne F44SecondStep
 rts
F44SecondStep:
 IF F46
 jmp F46ExtraStep
 ELSE
 jmp F44ShotSubstep
 ENDIF
 ENDIF
 IF F45
; RoomDone 26..3: 24 presentation frames. No new persistent RAM.
F45StartDeath:
 lda #0
 sta Shot ; suppress missile while its shared P0 color is red
 lda #26
 sta RoomDone
 rts
F45Hold:
 jsr DeathTicks ; existing NPC explosions finish on their original cadence
 lda KeyState
 cmp #3
 bne F45HoldReady
 lsr KeyState ; normalize freshly dropped key, never pick up while dying
F45HoldReady:
 jmp F45AfterHold
 ENDIF
 IF * > $f900
 ERR
 ENDIF
