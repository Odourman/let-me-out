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
 IF * > $fa00
 ERR
 ENDIF
