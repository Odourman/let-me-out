 processor 6502
Tile=$8f
RoomNumber=$ba
 ORG $f000
MapHitPoint:
 cmp #160
 bcs Solid
 cpy #176
 bcs Solid
 tax
 lda MapColumnByte,x
 clc
 adc MapRowOffset,y
 sta Tile
 lda MapColumnMask,x
 ldx RoomNumber
 beq RoomA
 dex
 beq RoomB
 dex
 beq RoomC
 dex
 bne Solid
 ldx Tile
 and CollisionD_OPEN_01,x
 jmp TestWall
RoomA:
 ldx Tile
 and CollisionA_OPEN_01,x
 jmp TestWall
RoomB:
 ldx Tile
 and CollisionB_OPEN_02,x
 jmp TestWall
RoomC:
 ldx Tile
 and CollisionC_OPEN_01,x
TestWall:
 beq Open
Solid:
 sec
 jmp MapReturn
Open:
 clc
 jmp MapReturn

 include "rooms.inc"
 ORG $f600
MapRowOffset:
 REPEAT 22
 ds 8,(*-MapRowOffset)/8*5
 REPEND
MapColumnByte:
 REPEAT 5
 ds 32,(*-MapColumnByte)/32
 REPEND
MapColumnMask:
 REPEAT 5
 byte 1,1,1,1,2,2,2,2,4,4,4,4,8,8,8,8
 byte 16,16,16,16,32,32,32,32,64,64,64,64,128,128,128,128
 REPEND

 ORG $ff30
 ds 3,0
 jmp MapHitPoint
MapReturn:
 sta $fff7
 ORG $ff80
 sta $fff6
 ORG $fffa
 word $ff80,$ff80,$ff80
