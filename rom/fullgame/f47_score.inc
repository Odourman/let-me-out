; Points is permanent binary S; ScoreBCD is visible P. Preview backup
; is the idle fifth Life byte (never a live actor in F_FOUR).
F47Commit:
 IF XV
 jsr F47InitPreview
 ELSE
 lda #0
 sta Life+4
 ENDIF
 tya
 beq F47CommitDone
 lda F47Gain,y
 clc
 adc Points
 sta Points
 lda PointsHi
 adc #0
 sta PointsHi
 bcc F47NoCap
 jmp FinalScoreCap
F47NoCap:
 ldx #0
 cpy #2
 bcc F47BCDLoReady
 inx
F47BCDLoReady:
 lda F47BCDLo-1,y
F47BCDAdd:
 sed
 clc
 adc ScoreBCD0
 sta ScoreBCD0
 txa
 adc ScoreBCD1
 sta ScoreBCD1
 lda ScoreBCD2
 adc #0
 sta ScoreBCD2
 cld
F47CommitDone:
 rts
F47Gain:
 byte 0,60,120,180
ArcadeLifeCheck:
 lda ScoreBCD1
 and #$f0
 lsr
 lsr
 lsr
 sta Tile
 lda ScoreBCD1
 and #$0f
 cmp #5
 lda Tile
 ldx ScoreBCD2
 adc F47Tens,x
 jmp F47CheckGate
