; HEALTH EXPERIMENT ONLY: same six collision samples, paired across two rows.
; RIOT MapPtr low=0 is initialized in ActiveRoom; x/y bounds preserve old wrap
; behavior because TX/TY <=152/167 exactly characterize a complete 8x9 box.
; Scratch Tile and MapSavedY are dead outside this call; Tmp is preserved.
 IFCONST EMERGENCY
 IF EMERGENCY
EmergencyDirectionMask:
 byte 0,$80,0,$c0
 ENDIF
 ENDIF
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
 IF B10
 IF MODE_XXIII
B10Patrol:
 lda FinalModLow,x
 cmp #$40
 lda #0
 bcs B10PatrolDone
 lda #1
B10PatrolDone:
 rts
ModeRates:
 ; High nibble used for clock modulo 3 == 0, low nibble otherwise.
 byte $12,$12,$22,$22,$22,$23,$23,$23,$43,$43,$43,$43
 byte 0,0,0,0
 byte $33,$33,$43,$43,$43,$34,$34,$34,$44,$44,$44,$44
 ELSE
B10Hunt:
 lda CapStart
 ldy #2
 cmp #2
 bcc B10Rare
 cmp #5
 bcs B10High
 jmp B10Mid
B10High:
 cmp #8
 bcs B10Last
 iny
 jmp B10Third
B10Rare:
 txa
 and #3
 bne B10Default
 lda FinalModLow,x
 cmp #$40
 bcs B10Default
 lda #3 ; Y was 2
 rts
B10Default:
 tya
 rts
B10Last:
 lda #4
 rts
 ENDIF
 ds $f9f7-*,0
 ELSE
CurveOuter:
 ; FrameClock wraps at 60; slots advance mod5, phase mod3 is fair per actor.
 ldx FrameClock
 lda FinalModLow,x
 cmp #$40
 lda #0
 rol
 tax
 lda CapStart
 IF XV>=3
 cmp #5
 ELSE
 cmp #8
 ENDIF
 txa
 rol
 tax
 tya
 ora CurveOffsets,x
 tay
 ldx Actor
 rts
CurveOffsets:
 IF XV>=3
 byte 4,4,4,8 ; calibration only
 ELSE
 byte 0,12,4,8
 ENDIF
 IF P15
 ; MUSIC_V4 does not call legacy TickAlarm; preserve StopAlarm address.
P15Plan:
 lda FrameClock
 and #3
 cmp #3 ; forthcoming clock modulo 4 is zero
 ldy #1
 bcc P15PlanDone
 iny
P15PlanDone:
 jmp BZStride
 ds $f9f7-*,0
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
 ENDIF ; P15
 ENDIF ; B10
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
