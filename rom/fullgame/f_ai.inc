; Final F2: calculate all-peer vertical band delta in VBLANK, consume cheaply
; at the next scheduled hunt update. No extra RAM, no additional retries.
; Old D3-inactive bank2 Plan region only. F800 setup table retained.
 include "final_alias.inc"
 ORG $f690
Plan:
 jmp FinalPlanReturn
 IF BZ
FPrep:
 ; Only direction choice is changed. The actual legal move, stride,
 ; wall/contact checks, and death/key ownership remain original.
 lda #0
 sta PlanOrigin
 IF BZ>=4
 jmp F466PreShot
BZAfterCache:
 ENDIF
 ldx Quota
 cpx #NPCCount
 bcs BZPrepDone
 lda Life,x
 bpl BZPrepDone
 bit $0285
 bmi BZPrepDone
 lda INTIM
 IF EMERGENCY
 ; Unchanged early admission thresholds, indexed by the 0/1 Shot flag.
 ldy Shot
 cmp EmergencyEarlyMin,y
 bcs BZCalc
 ELSE
 IF BZ>=4
 ldy Shot
 beq BZNoShotBudget
 cmp #22
 IF EMERGENCY
 bcs BZCalc
 bcc BZPrepDone
 ELSE
 bcc BZPrepDone
 bcs BZGo
 ENDIF
BZNoShotBudget:
 cmp #19
 ELSE
 cmp #24
 ENDIF
 IF EMERGENCY
 bcs BZCalc
 ELSE
 bcc BZPrepDone
BZGo:
 jmp BZCalc
 ENDIF
 ENDIF ; EMERGENCY early budget
BZPrepDone:
 IF BZ>=4
 jmp FinalPlanReturn
 ELSE
 jmp F466PreShot
 ENDIF
 IF EMERGENCY
; Late admission, before the bank-0 corridor detour. The timer's
; fractional DIV64 phase is unknown: use its worst possible residue.
; Shot is a 0/1 gameplay flag. X is restored; Y and low BZ plan survive.
EmergencyBudget:
 ; Preserve the original RIOT sampling cycle: STY zp replaces LDX zp.
 ; X still owns Quota. TY owns the direction, TX's down endpoint is dead.
 sty TY
 lda INTIM
DualTimerSample:
 sta TX
 ; QueueX is the already frozen first render queue coordinate.
 lda QueueX
 cmp #138
 jmp DualDispatch
 ds $f6c5-*,0
EmergencyYGuard:
 ; Only prequalify if the intended vertical sign has a render veto.
 lda PY
 cmp Tmp
 lda PlanOrigin
 bcs EmergencyDownVeto
 lsr
EmergencyDownVeto:
 lsr
 bcc BZPrepDone
 lda Hunt
 beq BZPrepDone
 jmp EmergencyGate
 ENDIF
BZCalc:
 lda NY,x
 sta Tmp ; original Y, used for peer side
 ; exact forthcoming movement stride (Hunt=0: 1), including frame wrap.
 IF BZ=5
 ldy #4
 lda Hunt
 bne BZStride
 ldy #1
 ELSE
 IF P15
 lda Hunt
 bne BZHunt
 jmp P15Predict
BZHunt:
 IF B10
 ldx FrameClock
 inx
 jsr B10Hunt
 jmp B10PlanDone
 IF MODE_XXIII
B10Hunt:
 ; The four-slot scheduler visits each of three clock phases five times
 ; per actor during every 60 contiguous active frames.
 ldy CapStart
 lda FinalModLow,x
 cmp #$40
 lda ModeRates,y
 bcs ModeRegular
 lsr
 lsr
 lsr
 lsr
ModeRegular:
 and #15
 rts
 ds $f703-*,0
 ELSE
B10Patrol:
 ldy #0
B10Third:
 ; Y=0 patrol; Y=3 hunt III. Carry set unless clock mod6=0.
 txa
 lsr
 bcs B10Unit
 lda FinalModLow,x
 cmp #$40
B10Unit:
 tya
 bne B10ThirdResult
 rol
 rts
B10ThirdResult:
 bcs B10ThirdDone
 lda #4
B10ThirdDone:
 rts
 ds $f703-*,0
 ENDIF
P15Plan:
 ldx FrameClock
 inx
 jsr B10Patrol
B10PlanDone:
 tay
 ENDIF ; B10
 ELSE
 IF XV>=5
 ldy #2
 ELSE
 ldy #1
 ENDIF
 lda Hunt
 beq BZStride
 ENDIF
 IF B10=0
 lda CapStart
 IF XV>=3
 cmp #2
 bcc BZOuter
 cmp #5
 ELSE
 cmp #4
 bcc BZOuter
 cmp #8
 ENDIF
 bcs BZOuter
 IF XV>=3
 ldy #2
 ELSE
 ldy #2
 ENDIF
 lda FrameClock
 lsr
 bcs BZStride
 iny
 bne BZStride
BZOuter:
 ldx FrameClock
 IF P15
 lda FinalModLow+1,x ; next clock, same table index; recovers one byte and two cycles
 ELSE
 inx
 lda FinalModLow,x
 ENDIF
 cmp #$40
 lda #0
 rol
 IF EMERGENCY
 ldx CapStart
 cpx #5
 ELSE
 tax
 lda CapStart
 IF XV>=3
 cmp #5
 ELSE
 cmp #8
 ENDIF
 txa
 ENDIF
 rol
 tax
 ldy BZStrides,x
 ENDIF ; B10=0
 ENDIF
BZStride:
 sty Tile
 IF EMERGENCY
 lda Tmp
 clc
 adc #9
 sta $de ; original end, legal Y+9 does not carry
 adc Tile
 sta TX ; downward candidate end
 ELSE
 lda Tmp
 clc
 adc Tile
 adc #9 ; carry clear for legitimate Y<=159+4
 sta TX ; downward candidate end
 ENDIF
 lda Tmp
 sec
 sbc Tile
 tay
 lda SetupTable,y
 sta TY ; upward candidate setup
 IF EMERGENCY=0
 lda Tmp
 clc
 adc #9
 sta $de ; original end
 ENDIF
 ldy Tmp
 lda SetupTable,y
 sta $ed ; original setup
 ldx #NPCCount-1
BZPeer:
 cpx Quota
 beq BZNext
 lda Life,x
 cmp #2 ; living and dying, excluding Life1 expiring before movement
 bcc BZNext
 lda NY,x
 cmp Tmp
 beq BZSame
 bcc BZAbove
 tay
 lda SetupTable,y
 cmp TX
 bcs BZNext
 IF EMERGENCY
 ; A still contains the peer setup row. Share the existing bit setters.
 cmp $de
 bcc BZSameBelow
 lda #1
 bne BZSetMask
 ELSE
 lda PlanOrigin
 ora #1 ; down increases an overlap or creates a new interval conflict
 sta PlanOrigin
 lda SetupTable,y
 cmp $de
 bcs BZNext
 lda PlanOrigin
 ora #4 ; currently conflicts with a peer below: may escape upward
 bne BZSet
 ENDIF
BZAbove:
 ; CMP Tmp / BCC BZAbove established C=0.
 IF EMERGENCY
 ; With a legal anchor, end=NY+9 never wraps. Comparing end-1
 ; replaces <= with < in both tests, retaining the exact intervals.
 adc #8
 cmp TY
 bcc BZNext
 cmp $ed
 bcs BZSameAbove
BZAboveOnly:
 lda #2
 bne BZSetMask
 ELSE
 adc #9
 cmp TY
 bcc BZNext
 beq BZNext
 tay
 lda PlanOrigin
 ora #2
 sta PlanOrigin
 cpy $ed
 bcc BZNext
 beq BZNext
 lda PlanOrigin
 ora #8 ; currently conflicts with a peer above: may escape downward
 bne BZSet
 ENDIF
BZSame:
 ; Equal-Y injected/unexpected histories must not freeze. Stable ID
 ; breaks symmetry. Move the higher identity downward, lower upward.
 cpx Quota ; C=1 if peer has higher index
 bcc BZSameAbove
BZSameBelow:
 IF EMERGENCY
 lda #5
 bne BZSetMask
BZSameAbove:
 lda #10
BZSetMask:
 ora PlanOrigin
 ELSE
 lda PlanOrigin
 ora #5
 bne BZSet
BZSameAbove:
 lda PlanOrigin
 ora #10
 ENDIF
BZSet:
 sta PlanOrigin
BZNext:
 dex
 bpl BZPeer
 IF EMERGENCY
 jmp EmergencyYGuard
 ELSE
 jmp BZPrepDone
 ENDIF
 IF EMERGENCY=0
BZStrides:
 IF XV>=3
 byte 2,4,3,4
 ELSE
 byte 1,4,2,3
 ENDIF
 ENDIF
 IF EMERGENCY=0
BZDirMask:
 byte 0,1,0,2
 ENDIF
BZChoose:
 IF EMERGENCY
 ; A negative precomputed plan encodes the one physically clear vertical
 ; direction, checked against actual TryDir. Clear scratch flag before
 ; the original move/retry. All non-eligible plans take ordinary BZ4.
 lda PlanOrigin
 bmi BZEligible
BZPlain:
 cmp #5
 bne BZChooseAbove
 lda #3
 bne BZChooseStore
BZChooseAbove:
 cmp #10
 bne BZChooseTest
 lda #1
 bne BZChooseStore
BZChooseTest:
 ; X is still Actor from UpdateNpc; Y is scratch.
 ldy TryDir
 lda BZDirMask,y
 bit PlanOrigin
 beq BZChooseEnd
 lda PX
 cmp NX,x
 lda #0
 bcs BZChooseStore
 lda #2
BZChooseStore:
 sta TryDir
BZChooseEnd:
 jmp F465PrepareStrideActor
BZEligible:
 ; Only the actual post-player-update vertical direction qualified in
 ; VBLANK may bypass BZ. High-only XOR preserves the original low plan.
 ldy TryDir
 eor EmergencyDirectionMask,y
 sta PlanOrigin
 cmp #16
 bcc BZEligibleEnd
 and #15
 sta PlanOrigin
 bpl BZPlain
BZEligibleEnd:
 jmp F465StrideYReady
 ELSE
 IF EMERGENCY
 lda PlanOrigin
 beq BZChooseEnd
 jmp EmergencyGate
BZChooseOriginal:
 ENDIF
 IF BZ!=2
 ; Strict recovery: when already intersecting and only one outward
 ; vertical direction is free, resolve even if greedy was horizontal.
 lda PlanOrigin
 and #15
 cmp #5
 bne BZChooseAbove
 lda #3
 bne BZChooseStore
BZChooseAbove:
 cmp #10
 bne BZChooseTest
 lda #1
 bne BZChooseStore
 ENDIF
BZChooseTest:
 ldx TryDir
 lda BZDirMask,x
 bit PlanOrigin
 beq BZChooseEnd
 ldx Actor
 lda PX
 cmp NX,x
 lda #0
 bcs BZChooseStore
 lda #2
BZChooseStore:
 sta TryDir
BZChooseEnd:
 jmp F465PrepareStride
 ENDIF
BZRetryCheck:
 IF BZ!=2
 ; A forbidden second vertical move becomes the other horizontal
 ; direction. There is still exactly the original two-attempt budget.
 IF EMERGENCY
 tax
 lda BZDirMask,x
 bit PlanOrigin
 beq BZRetryAccept
 lda TryDir
 eor #2
 bpl BZRetryStore
BZRetryAccept:
 txa
BZRetryStore:
 ELSE
 tay
 tax
 lda BZDirMask,x
 bit PlanOrigin
 beq BZRetryAccept
 lda TryDir
 eor #2
 tay
BZRetryAccept:
 tya
 ENDIF
 ENDIF
 IF XV>=4
 ldx #0
 stx Sound ; unit fallback, preserve direction in A
 ENDIF
 sta TryDir
 jmp FRetryContinue
 ELSE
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
 ENDIF
 IF EMERGENCY
 ; Fixed BZ4 does not reference these historical non-BZ tokens.
 IF MODE_XXIII
ModeStartGame:
 lda CapStart
 and #$10
 sta CapStart
 jmp ResetGame
 ENDIF
 ds $f7d1-*,0
 ELSE
FToken:
 byte $80,$90,$a0,$b0,$c0
FTokenLow:
 byte $00,$10,$20,$30,$40
 ENDIF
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
 IF EMERGENCY
BZDirMask:
 byte 0,1,0,2
 ENDIF
 IF * > $f800
 ERR
 ENDIF
 include "final_setup_table.inc"
 ORG $f8b0
FChoose:
 lda #2
 sta Retry
 IF BZ
 jmp BZChoose
 ELSE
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
 ENDIF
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
 IF XV
 ORG $f8dc
 IF SCOREFLOOR
; Convert committed packed decimal into binary Points for exact legacy representation.
SFConvert:
 lda ScoreBCD2
 sta Points
 lda #0
 sta PointsHi
 ldx #1
SFConvByte:
 lda ScoreBCD0,x
 lsr
 lsr
 lsr
 lsr
 jsr SFConvDigit
 lda ScoreBCD0,x
 and #15
 jsr SFConvDigit
 dex
 bpl SFConvByte
 rts
 IF EMERGENCY
EmergencyBudgetMin:
 byte 16,18
EmergencyEarlyMin:
 byte 19,22
 ENDIF
 ds $f8ff-*,0
 ELSE
XVCompute:
 cpy #5
 bcs XVNonNegative
 jmp XVNegative
XVNonNegative:
 lda PointsHi
 cmp #$ff
 bne XVLookup
 lda Points
 cmp #196
 bcc XVLookup
XVCap:
 sed
 lda #$35
 sbc ScoreBCD0
 sta Life+4
 cld
 lda #0
 jmp XVStoreHigh
XVLookup:
 jmp XVLookupFar
 ENDIF ; SCOREFLOOR
 ENDIF
 IF * > $f900
 ERR
 ENDIF
