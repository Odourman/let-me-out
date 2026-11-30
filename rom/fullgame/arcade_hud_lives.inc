 ORG $f3c6
HudLives:
 sta WSYNC
 lda Lives
 and #15
 tax
 lda HudSmallBCD,x
 sta Tile
 lda Lives
 lsr
 lsr
 lsr
 lsr
 tax
 sed
 clc
 lda HudSixteenBCD,x
 adc Tile
 cld
 tax
 and #15
 sta HudLifeO
 txa
 lsr
 lsr
 lsr
 lsr
 sta HudLifeT
 ldx HudD0
 lda HudRevHi0,x
 jmp HudRow0
 IF * > $f400
 ERR
 ENDIF
