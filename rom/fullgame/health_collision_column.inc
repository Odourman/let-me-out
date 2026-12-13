 ORG $faad
HealthHitColumn:
 IF F461
 IF F463
 IF F464=0
; F462 packed dictionary does not call the legacy F461 crossing routine.
; Reject on both axes before retaining the highest possible target index.
F463PrefixX:
 lda Sound
 sec
 sbc NX,x
 cmp #14
 bcc F463PrefixXYFound
 jmp F463PrefixNext
F463PrefixXYFound:
 inx
 stx MapSavedY
 jmp ShotTarget
 ENDIF
 IF F47
F47KillPreview:
 IF SCOREFLOOR
 ; Native distinct accepted kill, clamp at this event, discard unapplied debit.
 sed
 sec
 lda Life+4
 sbc #$60
 sta Life+4
 lda BridgeX
 sbc #0
 sta BridgeX
 lda XVSign
 sbc #0
 jmp SFFinishKill
 ELSE
 IF XV
 jmp XVPreview
 ELSE
 lda BridgeX ; inactive EffectId under MUSIC_V4, room potential
 bmi F47FirstKill
 lda #0
 sta BridgeX
 sta Life+4
 rts
F47FirstKill:
 and #$7f
 sta BridgeX
 rts
 ENDIF ; XV
 ENDIF ; SCOREFLOOR
 ENDIF
 IF XV && SCOREFLOOR=0
XVFloor:
 sed
 sec
 lda #0
 sbc ScoreBCD0
 sta Life+4
 lda #0
 sbc ScoreBCD1
 cld
 jmp XVStoreHigh
 ENDIF
 ds $fac3-*,0
 ELSE
F461BoxCross:
 ; C=1 from CPX #25. Y indexes bottom row of first column.
 iny
 lda (MapPtr),y
 sta Tile
 tya
 sbc #5
 tay
 lda (MapPtr),y
 ora Tile
 lsr
 bcs F461CrossDone ; bit 0 blocked
 cpx #29
 bcc F461CrossDone ; bit 1 not needed
 lsr ; C = second column bit 1
F461CrossDone:
 rts
 ENDIF
 ELSE
 IF FAST_BOX
 ldy Tile
 lda (MapPtr),y
 and MapSavedY
 bne HealthColumnWall
 tya
 clc
 adc #5
 tay
 lda (MapPtr),y
 and MapSavedY
 beq HealthColumnOpen
HealthColumnWall:
 ELSE
 lda ColumnByte,x
 clc
 adc Tile
 tay
 lda (MapPtr),y
 sta MapSavedY
 tya
 clc
 adc #5
 tay
 lda (MapPtr),y
 ora MapSavedY
 and ColumnMask,x
 beq HealthColumnOpen
 ENDIF
 sec
 rts
HealthColumnOpen:
 clc
 rts
 ENDIF
 IF POLISH
 include "polish_best.inc"
 ENDIF
 IF CURVE_AUDIO
 ORG $fae9
 IF F47
 IF SCOREFLOOR
SFFinishKill:
 cld
 bcc SFKillFloor
 sta XVSign
 rts
SFKillFloor:
 jmp SFZero
 IF EMERGENCY
EmergencyPeerSetup:
 lda NX,x
 clc
 adc #7
 tay
 ldx #3
 jmp EmergencyPeer
 ENDIF
 ds $fafd-*,0
 ELSE
F47BCDLo:
 byte $60,$20,$80
 IF XV
XVLookupFar:
 lda XVDeltaLo,y
 sta Life+4
 lda XVDeltaHi,y
XVStoreHigh:
 sta BridgeX
 bpl XVSetSign
 lda #$99
XVSetSign:
 sta XVSign
 rts
 ENDIF
 ENDIF ; SCOREFLOOR
 ELSE
AudioEnvelope:
 lda EffectId
 cmp #2
 beq KeyHighTone
 cmp #1
 bne EnvelopeDone
 lda #29
 bne EnvelopeFreq
KeyHighTone:
 lda #5
EnvelopeFreq:
 sta AUDF0
EnvelopeDone:
 rts
 ENDIF ; F47
 ENDIF
 IF * > $fb00
 ERR
 ENDIF
