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
