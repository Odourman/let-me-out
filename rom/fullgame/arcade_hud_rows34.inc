 ORG $f460
HudRow3:
 sta WSYNC
 sta PF0
 ldx HudD1
 lda HudNormHi3,x
 ldx HudD2
 ora HudNormLo3,x
 sta PF1
 ldx HudD3
 lda HudRevLo3,x
 ldx HudD4
 ora HudRevHi3,x
 sta PF2
 lda #0
 sta PF0
 sta PF1
 ldx HudLifeT
 lda HudRevLo3,x
 ldx HudLifeO
 ora HudRevHi3,x
 sta PF2
 ldx HudD0
 lda HudRevHi4,x
 jmp HudRow4
HudRow4:
 sta WSYNC
 sta PF0
 ldx HudD1
 lda HudNormHi4,x
 ldx HudD2
 ora HudNormLo4,x
 sta PF1
 ldx HudD3
 lda HudRevLo4,x
 ldx HudD4
 ora HudRevHi4,x
 sta PF2
 lda #0
 sta PF0
 sta PF1
 ldx HudLifeT
 lda HudRevLo4,x
 ldx HudLifeO
 ora HudRevHi4,x
 sta PF2
 sta WSYNC
 lda #2
 sta VBLANK
 lda #$26
 sta COLUPF
 lda #1
 sta CTRLPF
 IF POLISH
 lda #38
 ELSE
 IF FINAL_OVERSCAN
 lda #37
 ELSE
 lda #35
 ENDIF
 ENDIF
 bit PX
 nop
 sta TIM64T
 inc FrameClock
 jmp GameBank
 IF * > $f500
 ERR
 ENDIF
