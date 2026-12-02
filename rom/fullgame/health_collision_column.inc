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
 ; Rotate over all four peers across successive five-frame actor slots.
 ; Quota is (Actor+1) mod 5 and FrameClock mod 4 advances by one per visit.
 ; Only A is saved; no persistent RIOT state is allocated.
RenderPeerIndex:
 pha
 lda FrameClock
 and #3
 clc
 adc Quota
 cmp #5
 bcc PeerIndexReady
 sbc #5
PeerIndexReady:
 tax
 pla
 rts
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
