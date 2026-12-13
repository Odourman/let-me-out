; Points is permanent binary S; ScoreBCD is visible P. Preview backup
; is the idle fifth Life byte (never a live actor in F_FOUR).
 IF SCOREFLOOR
F47Commit:
 ; Exit award is already applied to P exactly once. Commit P without survivor recomputation.
 lda Life+4
 sta ScoreBCD0
 lda BridgeX
 sta ScoreBCD1
 lda XVSign
 sta ScoreBCD2
 jmp SFConvert
SFConvDigit:
 ; 16-bit Horner step: Points = 10*Points + A. Scratch dead at committed exit.
 sta Tmp
 asl Points
 rol PointsHi
 lda PointsHi
 sta Tile
 lda Points
 asl
 rol PointsHi
 asl
 rol PointsHi
 clc
 adc Points
 sta Points
 lda PointsHi
 adc Tile
 sta PointsHi
 clc
 lda Points
 adc Tmp
 sta Points
 bcc SFConvDone
 inc PointsHi
SFConvDone:
 rts
 ds $f9a8-*,0
 ELSE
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
 ENDIF ; SCOREFLOOR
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
