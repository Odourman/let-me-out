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
