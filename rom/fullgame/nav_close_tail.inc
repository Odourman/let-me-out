 ORG $ffb8
NavEntry:
 ldx Quota
 IF NAV=3
 ; BZ has already checked valid living quota; route only on blocked/sticky state.
 lda NDir,x
 and #$c0
 beq NavSkip
 ELSE
 cpx #4
 bcs NavSkip
 lda Life,x
 bpl NavSkip
 ENDIF
 lda Hunt
 beq NavSkip
 bit $0285
 bmi NavSkip
 lda INTIM
 cmp #14
 bcc NavSkip
 lda PX
 jsr NavLane
 sta TX
 lda NX,x
 jsr NavLane
 sta TY
 jmp NavMain
NavSkip:
 jmp NavReturn
NavSpine:
 byte 20,20,8,20
NavLeft:
 byte 30,44,52,44
NavRight:
 byte 122,108,100,108
 IF * > $fff6
 ERR
 ENDIF
