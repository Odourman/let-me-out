 ORG $ff00
InitForms:
 IF ARCADE
 ; Accepted room draw: independent two-bit form fields, carrier chosen
 ; separately by ChooseCarrier. F_FOUR uses low8 and high2 of 1..FC00.
 lda RNGHi
 sta Tile
 lda RandomState
 sta Tmp
 ldx #NPCCount-1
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
 ldx #NPCCount-1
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
