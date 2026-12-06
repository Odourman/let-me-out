; Final F2: calculate all-peer vertical band delta in VBLANK, consume cheaply
; at the next scheduled hunt update. No extra RAM, no additional retries.
; Old D3-inactive bank2 Plan region only. F800 setup table retained.
 include "final_alias.inc"
 ORG $f690
Plan:
 jmp FinalPlanReturn
FPrep:
 lda #0
 sta PlanOrigin
 lda Hunt
 bne FPGuard327
 jmp FPrepDone
FPGuard327:
 ldx Quota
 IF F_FOUR
 cpx #NPCCount
 bcc FPrepActor
 jmp FPrepDone
FPrepActor:
 ENDIF
 lda Life,x
 bmi FPGuard365
 jmp FPrepDone
FPGuard365:
 lda NDir,x
 bpl FPGuard392
 jmp FPrepDone
FPGuard392:
 lda $0285
 bpl FPGuard418
 jmp FPrepDone
FPGuard418:
 lda INTIM
 cmp #19
 bcs FPGuard453
 jmp FPrepDone
FPGuard453:
 ; Player can move at most one unit per axis before the update. With
 ; both distances >=12 the cached signs stay valid and no close contact
 ; is traded away. Room/reset/menu paths skip movement before fresh plan.
 lda PX
 sec
 sbc NX,x
 bcc FPLeft
 cmp #12
 bcs FPGuard727
 jmp FPrepDone
FPGuard727:
 lda #0
 beq FPHReady
FPLeft:
 eor #255
 adc #1
 cmp #12
 bcs FPGuard799
 jmp FPrepDone
FPGuard799:
 lda #2
FPHReady:
 sta $ed
 lda PY
 sec
 sbc NY,x
 bcc FPUp
 cmp #12
 bcs FPGuard883
 jmp FPrepDone
FPGuard883:
 ldy #1
 bne FPVReady
FPUp:
 eor #255
 adc #1
 cmp #12
 bcs FPGuard953
 jmp FPrepDone
FPGuard953:
 ldy #3
FPVReady:
 sty $ee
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
 sta $de
 ldx #NPCCount-1
FPeer:
 cpx Quota
 beq FPeerNext
 lda Life,x
 cmp #2
 bcc FPeerNext ; Life0 absent; Life1 vanishes in DeathTicks before move.
 ldy NY,x
 lda SetupTable,y
 sta $d9
 tya
 clc
 adc #9
 sta $da
 lda $d9
 cmp TY
 bcs FNewConflict
 lda TX
 cmp $da
 bcs FNewConflict
 dec $de
FNewConflict:
 lda $d9
 cmp Tile
 bcs FPeerNext
 lda Tmp
 cmp $da
 bcs FPeerNext
 inc $de
FPeerNext:
 dex
 bpl FPeer
 lda $de
 IF F_GATE
 ; Do not perturb ordinary pursuit for a single pair difference.
 cmp #1
 beq FPrepDone
 cmp #$ff
 beq FPrepDone
 lda $de ; restore signed conflict delta after magnitude gate
 ENDIF
 beq FPrepDone
 bmi FPreferVertical
 lda $ed
 bpl FEncode
FPreferVertical:
 lda $ee
FEncode:
 ldx Quota
 ora FToken,x
 sta PlanOrigin
FPrepDone:
 IF F466
 jmp F466PreShot
 ELSE
 jmp FinalPlanReturn
 ENDIF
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
 bpl FChooseDone
 and #$70
 ldx Actor
 cmp FTokenLow,x
 bne FChooseDone
 lda PlanOrigin
 and #3
 sta $de
 lda TryDir
 clc
 adc #1
 and #3
 cmp $de
 bne FChooseDone
 sta TryDir
 lda #1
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
