F47CheckGate:
 cmp LifeGate
 bcc F47LifeDone
 beq F47LifeDone
 tax
 sbc LifeGate
 clc
 adc Lives
 sta Lives
 stx LifeGate
 lda #6
 jmp ArcadeSound
F47LifeDone:
 rts
F47Tens:
 byte 0,20,40,60,80,100,120
