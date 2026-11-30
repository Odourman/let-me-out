 IF HRETRIG
 include "hpair_retrigger_setup.inc"
 ELSE
HPairSetup:
 sta WSYNC
 sec
HPairCoarse:
 sbc #15
 bcs HPairCoarse
 eor #7
 asl
 asl
 asl
 asl
 sta HMP1
 sta RESP1
 lda #4
 sta NUSIZ1
 lda QueueLo,x
 sta P1Ptr
 lda QueueHi,x
 sta P1Ptr+1
 inx
 lda QueueY,x
 sta NextQueueY
 jmp HPairFirst
 ENDIF
