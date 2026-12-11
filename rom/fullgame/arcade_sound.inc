 IF MUSIC_V4
 ORG $fa6e
ArcadeSound:
 jmp MusicBridge
 IF F45
F45Dispatch:
 lda CapStart
 bmi F45Menu
 lda RoomDone
 cmp #3
 bcc F45Resume
 dec RoomDone
 jmp F45Hold
F45AfterHold:
 lda RoomDone
 cmp #2
 beq F45Resume
 jmp SkipUpdate
F45Menu:
 jmp MenuDispatch
F45Resume:
 jmp F45CheckLives
 ENDIF
 IF DUAL_PRIORITY && F_AI=0
 ; Renderer helper in previously unused bank2 gap. Audio code unchanged.
 include "final_refine_priority.inc"
 ENDIF
 ORG $fa90
MusicBridge:
 sta $fff7
 ORG $fa99
 rts
 IF F46
F46RememberSide:
 ldy Hunt
 beq F46StoreSide
 ldy Retry
 cpy #2
 IF XV>=2
 bne XVSideFallback
 jmp XVPersist
XVSideFallback:
 ora #$a0 ; one extra continued opportunity after first success
 ELSE
 beq F46StoreSide
 ora #$80
 ENDIF
F46StoreSide:
 sta NDir,x
 rts
 ENDIF
 ELSE
 IF CURVE_AUDIO
 ORG $fa6e
ArcadeSound:
 ; Pickup has priority until its short two-tone envelope completes.
 tay
 lda EffectId
 cmp #2
 bne CurvePlayEffect
 lda AudioTicks
 bne CurveSoundDone
CurvePlayEffect:
 sty EffectId
 lda ArcadeControl,y
 sta AUDC0
 lda ArcadeFrequency,y
 sta AUDF0
 lda ArcadeVolume,y
 sta AUDV0
 lda ArcadeDuration,y
 sta AudioTicks
CurveSoundDone:
 rts
ArcadeControl:
 byte 8,8,4,4,4,3,4
ArcadeFrequency:
 byte 6,12,12,8,4,30,2
ArcadeVolume:
 byte 5,8,8,7,9,10,9
ArcadeDuration:
 byte 4,12,12,7,14,18,18
 ELSE
 ORG $fa6e
ArcadeSound:
 ; Provisional TIA effects: shot, destruction, pickup, unlock, exit, death, extra life.
 ; Preserves X, so callers may be inside the NPC bonus/collision loop.
 tay
 lda ArcadeControl,y
 sta AUDC0
 lda ArcadeFrequency,y
 sta AUDF0
 lda ArcadeVolume,y
 sta AUDV0
 lda ArcadeDuration,y
 sta AudioTicks
 rts
ArcadeControl:
 byte 8,8,4,4,4,3,4
ArcadeFrequency:
 byte 12,25,12,8,4,30,2
ArcadeVolume:
 byte 5,8,8,7,9,10,9
ArcadeDuration:
 byte 4,10,8,7,14,18,18
ArcadeAudioTick:
 lda AudioTicks
 beq ArcadeAudioDone
 dec AudioTicks
 bne ArcadeAudioDone
 lda #0
 sta AUDV0
ArcadeAudioDone:
 rts

 ENDIF
 ENDIF
 IF HEALTH_FAST_COLLISION
 include "health_collision_column.inc"
 ENDIF
