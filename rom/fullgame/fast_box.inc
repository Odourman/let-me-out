FastBoxBody:
 ; 8x9 covers exactly two tile rows and two or three columns.
 lda TX
 cmp #153
 bcs FastBoxWall
 lda TY
 cmp #168
 bcs FastBoxWall
 tay
 lda RowOffset,y
 sta Tile
 lda TX
 and #31
 tax
 lda BoxMask,x
 sta MapSavedY
 ldx TX
 lda ColumnByte,x
 clc
 adc Tile
 sta Tile
 jsr HealthHitColumn
 bcs FastBoxDone
 lda TX
 and #31
 cmp #25
 bcc FastBoxDone
 cmp #29
 lda #1
 bcc FastSecondMask
 lda #3
FastSecondMask:
 sta MapSavedY
 inc Tile
 jmp HealthHitColumn
FastBoxWall:
 sec
FastBoxDone:
 rts
