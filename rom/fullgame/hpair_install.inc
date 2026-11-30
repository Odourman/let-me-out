 IF FLEX && ROOM_VIDEO && UNIFIED
FlexLeft7:
 nop
FlexLeft5:
 nop
FlexLeft3:
 jmp FlexLeft0
FlexLeft8:
 nop
FlexLeft6:
 nop
FlexLeft4:
 nop
FlexLeft2:
 nop
FlexLeft0:
 sta RESP1
 jmp (FivePtr)
 ds 7,0
 ELSE
HPairInstall:
 lda HPairY
 clc
 adc #10
 sta HPairEnd
 inx
 cpx SortI
 beq HPairAccept
 cmp QueueY,x
 bcc HPairAccept
 jmp HPairNoSlot
HPairAccept:
 dex
 stx HPairSlot
 jmp HPairSetPtr
 ENDIF
