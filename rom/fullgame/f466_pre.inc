 IF F466>=2
; A staged exact target scan. NDir+4 stores low five bits of best hit code
; (31=no hit), upper three bits = number of actors still to inspect.
; All actor/target side effects remain in the wall-first overscan routine.
F466PreShot:
 lda #0
 sta NDir+4
 lda Shot
 beq F466PreDone
 ; Valid in-screen renderer X bounds justify the reserved epilogue envelope.
 lda BX
 cmp #160
 bcs F466PreDone
 lda P0InitialX
 cmp #160
 bcs F466PreDone
 lda QueueX
 cmp #160
 bcs F466PreDone
 bit $0285
 bmi F466PreDone
 lda INTIM
 cmp #18
 bcc F466PreDone
 lda #31
 sta MapSavedY
 lda #3
 sta Retry
 lda #$80
 sta TryDir
 ldx Direction
 lda BX
 clc
 adc Dx,x
 clc
 adc #3
 sta Tile
 lda BY
 clc
 adc Dy,x
 clc
 adc #3
 tay
 jsr F466PathCalc
 inx ; -1 means completed, otherwise next index+1 = remaining count
 txa
 asl
 asl
 asl
 asl
 asl
 ora MapSavedY
 sta NDir+4
F466PreDone:
 IF BZ>=4
 jmp BZAfterCache
 ELSE
 jmp FinalPlanReturn
 ENDIF
F466UsePath:
 lda NDir+4
 beq F466ColdPath
 cmp #32
 bcc F466ApplyPath
 and #31
 sta MapSavedY
 lda NDir+4
 lsr
 lsr
 lsr
 lsr
 lsr
 tax
 dex
 bpl F466Remaining
F466ColdPath:
 IF F466>=3
 ; Cheap exact descending prefix on Y for newly launched / uncached shots.
 lda BY
 clc
 adc #3
 tay
 ldx #3
F466ColdPrefix:
 tya
 sec
 sbc NY,x
 cmp #15
 bcc F466ColdFound
 dex
 bpl F466ColdPrefix
 stx MapSavedY
 rts
F466ColdFound:
 ELSE
 ldx #3
 ENDIF
 lda #31
 sta MapSavedY
F466Remaining:
 stx Retry
 lda #0
 sta TryDir
 jsr F464PathFirst
 lda MapSavedY
F466ApplyPath:
 cmp #31
 bne F466StorePath
 lda #255
F466StorePath:
 sta MapSavedY
 cmp #8
 bcs F466NoHit
 jmp F464Hit
F466NoHit:
 rts
 IF F47
F47PickupSound:
 ; Same event2 values and order as V4, no bank bridge.
 lda #$2c
 sta AudioTicks
 lda #12
 sta AUDC0
 lda #14
 sta AUDF0
 lda #6
 sta AUDV0
 ; All actual pickups follow a carrier kill, so bit7 was cleared.
 IF SCOREFLOOR
 jmp SFAdd120
 ELSE
 IF XV
 jmp XVPreview
 ELSE
 lda BridgeX
 sta Life+4
 rts
 ENDIF
 ENDIF ; SCOREFLOOR
F47InitPreview:
 IF SCOREFLOOR
 lda ScoreBCD0
 sta Life+4
 lda ScoreBCD1
 sta BridgeX
 lda ScoreBCD2
 sta XVSign
 rts
SFZero:
 lda #0
 sta Life+4
 sta BridgeX
SFStoreSign:
 sta XVSign
 rts
SFCap:
 lda #$35
 sta Life+4
 lda #$55
 sta BridgeX
 lda #6
 IF MODE_XXIII
 bne SFStoreSign ; identical store/return, frees one local ROM byte
 ELSE
 sta XVSign
 rts
 ENDIF
 IF EMERGENCY
 IF MODE_XXIII
ModeResetTitle:
 lda CapStart
 and #$10
 ora #$e0
 sta CapStart
 jmp SkipUpdate
 ENDIF
 ds $f68b-*,0
EmergencySet:
 tya
 ora $f5
 sta $f5
 ELSE
 ds $f68f-*,0
 ENDIF
 ELSE
 IF XV
 lda #0
 sta Life+4
 jmp XVStoreHigh
XVMagnitude:
 byte 240,180,120,60,0
XVDeltaLo:
 byte $60,$20,$80,$40,0,$60
XVDeltaHi:
 byte $97,$98,$98,$99,0,0
XVNegative:
 lda PointsHi
 bne XVNegLookup
 lda Points
 cmp XVMagnitude,y
 bcs XVNegLookup
 jmp XVFloor
XVNegLookup:
 jmp XVLookupFar
 ELSE
 ; Potential is pending until first accepted android kill. No HUD change.
 lda PointsHi
 cmp #$ff
 bne F47PreviewNormal
 lda Points
 cmp #196
 bcc F47PreviewNormal
 sed
 lda #$35
 sbc ScoreBCD0
 cld
 jmp F47PreviewMark
F47PreviewNormal:
 lda #$60
F47PreviewMark:
 ora #$80
 sta BridgeX
 rts
 ENDIF ; XV
 ENDIF ; SCOREFLOOR
 ENDIF
 IF * > $f690
 ERR
 ENDIF
 ELSE
; End-of-planning only, before video consumes output. No logic is omitted.
; NDir+4 is the inactive fifth direction byte; init clears it and no actor uses it.
F466PreShot:
 lda #0
 sta NDir+4
 lda Shot
 beq F466PreDone
 bit $0285
 bmi F466PreDone
 lda INTIM
 cmp #20
 bcc F466PreDone
 ldx Direction
 lda BX
 clc
 adc Dx,x
 clc
 adc #3
 sta Tile
 lda BY
 clc
 adc Dy,x
 clc
 adc #3
 tay
 jsr F466PathCalc
 lda MapSavedY
 sta NDir+4
F466PreDone:
 IF BZ>=4
 jmp BZAfterCache
 ELSE
 jmp FinalPlanReturn
 ENDIF
 IF * > $f690
 ERR
 ENDIF
 ENDIF
