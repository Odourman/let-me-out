; All three maps start the interior with the same outer-wall-only row.
FirstInteriorRow:
 IF TOP_DOOR
 bne OppositeBorder
 ENDIF
 lda #$10
 sta PF0
 lda #0
 sta PF1
 sta PF2
 jmp RoomWallSprites
OppositeBorder:
 lda #$ff
 sta PF0
 sta PF1
 sta PF2
 jmp RoomWallSprites
