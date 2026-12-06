 ORG $fd00
 IF F464
 include "f464_path_tables.inc"
 include "f464_peer_low.inc"
 IF F47
 include "f47_gate.inc"
 ENDIF
 IF * > $fe52
 ERR
 ENDIF
 ELSE
AssistPlan:
 ldx FrameClock
 lda PriorityTable,x
 IF POLISH
 and #7
 ENDIF
 clc
 adc #2
 cmp #5
 bcc AssistIdReady
 sbc #5
AssistIdReady:
 sta AssistId
 lda #5
 sta AssistTry
AssistScan:
 ldx AssistId
 lda ActorBits,x
 bit ChosenMask
 bne AssistReject
 lda Life,x
 bpl AssistReject
 jmp AssistCompare
AssistReject:
 jmp AssistNext
AssistCompare:
 lda NY,x
 clc
 adc #9
 cmp PY
 bcc AssistUpper
 ; Lower NPC: player and any yellow shot finish before the switch.
 ldy NY,x
 lda SetupTable,y
 beq AssistReject
 sta QueueY+1
 lda PY
 clc
 adc #9
 cmp QueueY+1
 bcc AssistLowerShot
 beq AssistLowerShot
 bcs AssistReject
AssistLowerShot:
 lda Shot
 beq AssistLower
 lda BY
 cmp QueueY+1
 bcs AssistReject
AssistLower:
 lda NX,x
 sta QueueX+1
 lda NDir,x
 lsr
 lsr
 IF POLISH
 and #7
 cmp #4
 bcc .GaitReady
 adc #1
.GaitReady:
 ELSE
 and #3
 ENDIF
 tay
 lda ShapeLo,y
 sec
 sbc NY,x
 sta QueueLo+1
 lda ShapeHi,y
 sbc #0
 sta QueueHi+1
 IF PLAYER_WALK
 lda #$86 ; NPC P0 assist never reflected
 ELSE
 lda #$8e
 ENDIF
 sta QueueColor+1
 jmp AssistAccepted
AssistUpper:
 ; Upper NPC is drawn from VBLANK, then P0 returns to the player.
 ldy PY
 lda SetupTable,y
 beq AssistNext
 sta QueueY+1
 lda NY,x
 clc
 adc #9
 cmp QueueY+1
 bcc AssistUpperShot
 beq AssistUpperShot
 bcs AssistNext
AssistUpperShot:
 lda Shot
 beq AssistUpperInstall
 lda QueueY+1
 clc
 adc #2
 cmp BY
 bcc AssistUpperInstall
 beq AssistUpperInstall
 bcs AssistNext
AssistUpperInstall:
 lda PX
 sta QueueX+1
 lda P0Ptr
 sta QueueLo+1
 lda P0Ptr+1
 sta QueueHi+1
 IF PLAYER_WALK
 lda P0InitialColor ; retain actual player phase for the return switch
 ora #$80
 ELSE
 lda #$9e
 ENDIF
 sta QueueColor+1
 lda NX,x
 sta P0InitialX
 IF PLAYER_WALK
 lda #$06 ; white, no reflection
 ELSE
 lda #$0e
 ENDIF
 sta P0InitialColor
 lda NDir,x
 lsr
 lsr
 IF POLISH
 and #7
 cmp #4
 bcc .GaitReadyUpper
 adc #1
.GaitReadyUpper:
 ELSE
 and #3
 ENDIF
 tay
 lda ShapeLo,y
 sec
 sbc NY,x
 sta P0Ptr
 lda ShapeHi,y
 sbc #0
 sta P0Ptr+1
AssistAccepted:
 inc PlanCount
 rts
AssistNext:
 inc AssistId
 lda AssistId
 cmp #5
 bcc AssistContinue
 lda #0
 sta AssistId
AssistContinue:
 dec AssistTry
 beq AssistReturn
 jmp AssistScan
AssistReturn:
 rts
 include "final_plan_data.inc"
 ENDIF
 IF POLISH
 IF PLAYER_WALK
 ORG $fe52
 ELSE
 ORG $fe4e
 ENDIF
 IF CURVE_AUDIO
ArcadeAudioTick:
 IF MUSIC_V4
 lda #$ff
 jmp MusicBridge
 ELSE
 jsr TickAlarm
 lda AudioTicks
 beq CurveAudioDone
 dec AudioTicks
 beq CurveMute
 lda AudioTicks
 cmp #6
 bne CurveAudioDone
 jmp AudioEnvelope
CurveMute:
 lda #0
 sta AUDV0
CurveAudioDone:
 rts
 ENDIF
 ELSE
NpcStride:
 cmp #8
 bcs NpcFastStride
 lda FrameClock
 and #3
 bne NpcStrideDone
 beq NpcDoubleStride
NpcFastStride:
 lda FrameClock
 and #1
 bne NpcStrideDone
NpcDoubleStride:
 tya
 ora #4
 tay
NpcStrideDone:
 rts
 ENDIF
 IF * > $fe6d
 ERR
 ENDIF
 ENDIF
 IF * > $ff00
 ERR
 ENDIF
