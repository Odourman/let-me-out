 IF UNIFIED=0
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
 IF UNIFIED
 lda HPairX
 ELSE
 lda #4
 ENDIF
 sta NUSIZ1
 IF UNIFIED
 cmp #6
 bne HPairNormalSetup
 jmp HTripleSetupTail
HPairNormalSetup:
 ENDIF
 lda QueueLo,x
 sta P1Ptr
 lda QueueHi,x
 sta P1Ptr+1
 IF UNIFIED=0
 inx
 lda QueueY,x
 sta NextQueueY
 ENDIF
 jmp HPairFirst
 ENDIF
 ENDIF
