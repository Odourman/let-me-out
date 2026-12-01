 ORG $faad
HealthHitColumn:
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
 sec
 rts
HealthColumnOpen:
 clc
 rts
 IF * > $fb00
 ERR
 ENDIF
