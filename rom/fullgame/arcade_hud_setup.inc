 ORG $f09a
HudD0=QueueX
HudD1=QueueX+1
HudD2=QueueX+2
HudD3=QueueX+3
HudD4=QueueX+4
HudLifeT=QueueX+5
HudLifeO=QueueX+6
HudStart:
 lda #0
 sta PF0
 sta PF1
 sta PF2
 sta GRP0
 sta GRP1
 sta ENAM0
 sta ENAM1
 sta NUSIZ0
 sta NUSIZ1
 sta CTRLPF
 lda #$9a
 sta COLUPF
 sta WSYNC
 lda ScoreBCD2
 sta HudD0
 lda ScoreBCD1
 and #15
 sta HudD2
 lda ScoreBCD1
 lsr
 lsr
 lsr
 lsr
 sta HudD1
 lda ScoreBCD0
 and #15
 sta HudD4
 lda ScoreBCD0
 lsr
 lsr
 lsr
 lsr
 sta HudD3
 jmp HudLives
 IF * > $f100
 ERR
 ENDIF
