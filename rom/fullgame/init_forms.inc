 ORG $ff00
InitForms:
 ; Split a ten-bit room draw into five two-bit form IDs. Use
 ; disposable logic scratch before any collision or movement.
 lda FrameClock
 eor INTIM
 sta Tile
 jsr Random
 eor #$69
 sta Tmp
 ldx #4
RoomForms:
 lda Tmp
 and #3
 asl
 asl
 sta Sound
 lda NDir,x
 and #3
 ora Sound
 sta NDir,x
 lsr Tile
 ror Tmp
 lsr Tile
 ror Tmp
 dex
 bpl RoomForms
 rts
