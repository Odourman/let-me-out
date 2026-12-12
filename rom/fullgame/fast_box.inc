 IF F461
FastBoxBody:
 IF F462
 ; Exact precomputed blocked-anchor mask, including illegal starts.
 lda TX
 cmp #153
 bcs FastBoxWall
 lsr
 lsr
 tax
 IF F466>=2
 lda TY
 cmp #168
 bcs FastBoxWall
 lsr
 lsr
 IF F466>=3
 and #$fe
 ELSE
 lsr
 ENDIF
 ELSE
 ldy TY
 cpy #168
 bcs FastBoxWall
 lda RowOffset,y
 ENDIF
 tay
F466BoxRow:
 lda (MapPtr),y
 bmi F462BoxSpecial
 clc
 adc ColumnByte,x
 tay
 lda TX
 and #3
 beq F462BoxAligned
 lda ColumnMask,x
 and F462BoxThree,y
 jmp F462BoxResult
F462BoxAligned:
 lda ColumnMask,x
 and F462BoxTwo,y
F462BoxResult:
 bne FastBoxWall
 clc
 rts
F462BoxSpecial:
 cmp #255
 bne FastBoxWall
 lda TX
 cmp #4
 bcc FastBoxWall
 cmp #149
 bcs FastBoxWall
 clc
 rts
 ELSE
 ; Exact two-row union, same packed columns. X/Y clobbered as before.
 ldx TX
 cpx #153
 bcs FastBoxWall
 ldy TY
 cpy #168
 bcs FastBoxWall
 IF F462
 txa
 lsr
 lsr
 tax
 ENDIF
 lda ColumnByte,x
 clc
 adc RowOffset,y
 tay
 IF F462
 lda TX
 ELSE
 txa
 ENDIF
 and #31
 tax
 ; Column index + row offset <=104, carry is clear.
 lda (MapPtr),y
 sta Tile
 tya
 adc #5
 tay
 lda (MapPtr),y
 ora Tile
 and BoxMask,x
 bne FastBoxWall
 cpx #25
 bcc FastBoxDone
 ; second column only if the 8px box crosses a packed-byte edge.
 jmp F461BoxCross
 ENDIF
FastBoxWall:
 sec
FastBoxDone:
 rts
 ; Exact MUSIC_V4 shot event; no bank call or phase/RNG update.
F461ShotSound:
 IF AVSOUND & 1
 ; Route shot events through existing sound bridge. Preserve exact footprint.
 lda #0
 jmp MusicBridge
 ds 18,$ff
 ELSE
 lda AudioTicks
 and #$f0
 bne F461SoundDone
 lda #4
 sta AudioTicks
 lda #12
 sta AUDC0
 lda #14
 sta AUDF0
 lda #5
 sta AUDV0
F461SoundDone:
 rts
 ENDIF
 ELSE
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
 ENDIF
