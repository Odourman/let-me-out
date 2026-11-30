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
 lda HPairX
 sta NUSIZ1
 cmp #6
 bne HPairNormalSetup
 jmp HTripleSetupTail
HPairNormalSetup:
 lda QueueLo,x
 sta P1Ptr
 lda QueueHi,x
 sta P1Ptr+1

 jmp HPairFirst

; Reclaimed bank-3 scheduler region. No extra RIOT allocation:
; the third pointer borrows bridge scratch only with no key/shot.
HTripleSetupTail:
 lda QueueLo,x
 sta P1Ptr
 lda QueueHi,x
 sta P1Ptr+1
 lda #$0e
 sta COLUP1
 jmp HTripleFirst
HTripleLoop:
 sta WSYNC
 nop
 jmp HTripleBody
HTripleFirst:
 sta WSYNC
 sta HMOVE
 iny
HTripleBody:
 lda (P0Ptr),y
 sta GRP0
 lda (P1Ptr),y
 sta GRP1
 lda #0
 sta ENAM0
 nop
 nop
 nop
 nop
 lda (HPairPtr),y
 sta GRP1
 nop
 lda (BridgeOld),y
 sta GRP1
 iny
 cpy HPairEnd
 bne HTripleLoop
 jmp HPairExit
