; Only assembled in the C9 D3 boot bank. Planner already finished.
; Fixed C9 unused gaps f3f5..f45f, fc96..fcff. No extra bank switches.
 ORG $f3f5
FPrepGuard:
 lda #0
 sta PlanOrigin
 lda Hunt
 beq FPGuardFail
 ldx Quota
 cpx #NPCCount
 bcs FPGuardFail
 lda Life,x
 bpl FPGuardFail
 lda NDir,x
 bmi FPGuardFail
 bit $0285
 bmi FPGuardFail
 lda INTIM
 cmp #19
 bcc FPGuardFail
 ; No token for a transition or a carrier whose key will appear in DeathTicks.
 lda RoomDone
 bne FPGuardFail
 lda KeyState
 cmp #3
 beq FPGuardFail
 cmp #0
 bne FPDistance
 ldy Carrier
 lda Life,y
 cmp #1
 beq FPGuardFail
FPDistance:
 lda PX
 sec
 sbc NX,x
 ldy #0
 bcs FPHAbs
 eor #255
 adc #1
 ldy #2
FPHAbs:
 cmp #12
 bcc FPGuardFail
 sta $db
 sty $ed
 lda PY
 sec
 sbc NY,x
 ldy #1
 bcs FPVAbs
 eor #255
 adc #1
 ldy #3
FPVAbs:
 cmp #12
 bcc FPGuardFail
 sty $ee
 jmp FPGuardMath
FPGuardFail:
 jmp FPrepBridge
 IF * > $f460
 ERR
 ENDIF
