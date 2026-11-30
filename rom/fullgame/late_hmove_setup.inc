; Bounded alternate positioning zone: X+3 in 75..89.
; Enter after a normal preceding scanline, then anchor RESP1 at c47.
LateSetup:
 sta WSYNC
 sec
 sbc #90
 eor #15
 asl
 asl
 asl
 asl
 sta HMP1
 lda #$80
 sta HMP0
 sta HMM0
 bit PX
 nop
 nop
 nop
 nop
 nop
 nop
 nop
 nop
LateReset:
 sta RESP1
 jmp LateTail
