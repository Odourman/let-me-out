 ORG $f96e
 IF F47
 include "f47_score.inc"
 ELSE
ArcadeBCDAdd:
 ldy #0
 cmp #100
 bne ArcadeNotHundred
 iny
 lda #0
 beq ArcadeBCDDo
ArcadeNotHundred:
 cmp #50
 bne ArcadeFifteen
 lda #$50
 bne ArcadeBCDDo
ArcadeFifteen:
 IF F46
 lda #$45
 ELSE
 lda #$15
 ENDIF
ArcadeBCDDo:
 sed
 clc
 adc ScoreBCD0
 sta ScoreBCD0
 tya
 adc ScoreBCD1
 sta ScoreBCD1
 lda ScoreBCD2
 adc #0
 sta ScoreBCD2
 cld
 rts
ArcadeLifeCheck:
 ; Once per 500 + n*1000. Gate is packed BCD thousands ordinal.
 lda ScoreBCD1
 lsr
 lsr
 lsr
 lsr
 sta Tile
 lda ScoreBCD2
 asl
 asl
 asl
 asl
 ora Tile
 cmp LifeGate
 bcc ArcadeLifeDone
 bne ArcadeLifeAward
 lda ScoreBCD1
 and #15
 cmp #5
 bcc ArcadeLifeDone
ArcadeLifeAward:
 inc Lives
 sed
 lda LifeGate
 clc
 adc #1
 sta LifeGate
 cld
 lda #6
 jmp ArcadeSound
ArcadeLifeDone:
 rts

 ENDIF ; F47
 IF * > $f9c5
 ERR
 ENDIF
 IF HEALTH_FAST_COLLISION
 include "health_collision.inc"
 ENDIF
