HPairSetup:
 IF FLEX
 bit HPairX
 bpl FlexOrdinary
 jmp FlexSetup
FlexOrdinary:
 ENDIF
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
 IF FIVE
 bit HPairActor
 bmi FiveFirst
 ; Triple never has an active shot. Replace the first-line ENAM0 clear
 ; with the mode dispatch, keeping subsequent GRP1 write windows.
 lda (P0Ptr),y
 sta GRP0
 lda (P1Ptr),y
 sta GRP1
 bit PX
 nop
 jmp HTripleMiddle
 ENDIF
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
HTripleMiddle:
 lda (HPairPtr),y
 sta GRP1
 nop
 lda (TriplePtr),y
 sta GRP1
 iny
 cpy HPairEnd
 bne HTripleLoop
 jmp HPairExit

 IF FIVE
FiveLoop:
 sta WSYNC
 nop
 jmp FiveBody
FiveFirst:
 ; First line starts six cycles later than recurrent loop.
 lda (P0Ptr),y
 sta GRP0
 lda (P1Ptr),y
 sta GRP1
 jmp FiveMiddle
FiveBody:
 lda (P0Ptr),y
 sta GRP0
 lda (P1Ptr),y
 sta GRP1
 nop
 nop
 nop
 nop
FiveMiddle:
 ; Rewrite P0 while both P1 copies still have their first data.
 ; This removes one indirect fetch from the tight second-to-third P1 gap.
 lda (FivePtr),y
 sta GRP0
 lda (HPairPtr),y
 sta GRP1
 lda (TriplePtr),y
 sta GRP1
 iny
 cpy HPairEnd
 bne FiveLoop
 jmp FiveExit
FiveExit:
 sta WSYNC
 lda #0
 sta NUSIZ0
 jmp FiveExitSynced
 ENDIF

 IF FLEX
 ; Independently table-selected first and second RESP phase. P0 fetch is
 ; cycle compensated; planner proves the P1 reads' carry is constant.
FlexLoop:
 sta WSYNC
 tya
 clc
 adc P0Ptr
 lda (P0Ptr),y
 bcc FlexP0
FlexP0:
 sta GRP0
 lda (P1Ptr),y
 sta GRP1
 jmp (TriplePtr)
 ENDIF
