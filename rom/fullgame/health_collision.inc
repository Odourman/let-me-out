; HEALTH EXPERIMENT ONLY: same six collision samples, paired across two rows.
; RIOT MapPtr low=0 is initialized in ActiveRoom; x/y bounds preserve old wrap
; behavior because TX/TY <=152/167 exactly characterize a complete 8x9 box.
; Scratch Tile and MapSavedY are dead outside this call; Tmp is preserved.
 ORG $f9c5
HealthHitBox:
 IF FAST_BOX
 jmp FastBoxBody
 ELSE
 lda TX
 cmp #153
 bcs HealthBoxWall
 lda TY
 cmp #168
 bcs HealthBoxWall
 tay
 lda RowOffset,y
 sta Tile
 ldx TX
 jsr HealthHitColumn
 bcs HealthBoxDone
 lda TX
 clc
 adc #4
 tax
 jsr HealthHitColumn
 bcs HealthBoxDone
 lda TX
 clc
 adc #7
 tax
 jmp HealthHitColumn
 ENDIF
HealthBoxWall:
 sec
HealthBoxDone:
 rts
 IF CURVE_AUDIO
 ORG $f9ca
CurveOuter:
 ; FrameClock wraps at 60; slots advance mod5, phase mod3 is fair per actor.
 ldx FrameClock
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
 tay
 ldx Actor
 rts
CurveOffsets:
 byte 0,12,4,8
 IF RENDER_AI
 ; Old V3 siren tick is not called in MUSIC_V4. Preserve StopAlarm address.
RenderSign:
 byte 0,255,255,0
RenderAdjust:
 byte 0,0,1,255
RenderAlt:
 byte 1,2,3,0
 ELSE
TickAlarm:
 lda AlarmTicks
 beq TickAlarmDone
 cmp #3
 beq TickAlarmDone
 dec AlarmTicks
 lda AlarmTicks
 sta AUDF1
TickAlarmDone:
 rts
 ENDIF
 ORG $f9f7
StopAlarm:
 lda #0
 sta AlarmTicks
 sta AUDV1
 sta AudioTicks ; a terminal event owns the next transient, even during key tone
 rts
 ENDIF
 IF * > $fa00
 ERR
 ENDIF
