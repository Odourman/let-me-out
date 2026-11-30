; Park P1 at the right side before entering a two-strobe line kernel.
HPairSetup:
 sta WSYNC
 lda #0
 sta GRP1
 lda #1
 sta NUSIZ1
 lda QueueLo,x
 sta P1Ptr
 lda QueueHi,x
 sta P1Ptr+1
 inx
 lda QueueY,x
 sta NextQueueY
 nop
 nop
 nop
 nop
 nop
 nop
 nop
 nop
 nop
 sta RESP1
 iny
 jmp HPairLoop
