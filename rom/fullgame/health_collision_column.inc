 ORG $faad
HealthHitColumn:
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
 IF POLISH
 include "polish_best.inc"
 ENDIF
 IF CURVE_AUDIO
 ORG $fae9
 IF RENDER_AI
 ; Unused V3 envelope space in MUSIC_V4. For vertical baseline, allow the
 ; clockwise horizontal pursuit step first only when both axes progress.
RenderVerticalCheck:
 lda Sound
 cmp #8
 bcc RenderVerticalSet
 tya
 eor #3
 cmp TryDir
 bne RenderVerticalSet
 jmp RenderPeerStart
RenderVerticalSet:
 sty TryDir
 jmp StartAttempts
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
 ENDIF
 ENDIF
 IF * > $fb00
 ERR
 ENDIF
