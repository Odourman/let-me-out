 ORG $ff00
InitForms:
 IF ARCADE
 ; Accepted 16-bit room draw: five disjoint two-bit fields, all 4^5
 ; combinations. ChooseCarrier has already selected the independent
 ; mod-5 remainder from the same accepted 61440-state domain.
 lda RNGHi
 sta Tile
 lda RandomState
 sta Tmp
 ldx #4
ArcadeForms:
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
 bpl ArcadeForms
 rts
 ELSE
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
 ENDIF
