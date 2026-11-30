 IF FLEX && ROOM_VIDEO && UNIFIED
FlexPark:
 REPEAT 12
 nop
 REPEND
 sta RESP1
 iny
 jmp FlexLoop
 ds 3,0
 ELSE
HPairFindSlot:
 ldx SortI
HPairSlotLoop:
 dex
 bmi HPairNoSlot
 lda QueueX,x
 cmp HPairX
 bne HPairSlotLoop
 lda QueueY,x
 cmp HPairY
 bne HPairSlotLoop
 jmp HPairInstall
HPairNoSlot:
 IF HKEY
 rts
 ELSE
 ldy HPairActor
 jmp HPairNextActor
 ENDIF
 ENDIF
