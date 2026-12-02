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
AudioEnvelope:
 lda AudioTicks
 cmp #6
 bne EnvelopeDone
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
 IF * > $fb00
 ERR
 ENDIF
