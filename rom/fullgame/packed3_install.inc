 ORG $f6de
P3Install:
 lda NDir,x
 lsr
 lsr
 and #7
 cmp #4
 bcc P3Shape
 adc #1
P3Shape:
 tax
 sec
 lda D3ShapeLo,x
 sbc PlanOrigin
 sta QueueLo
 lda D3ShapeHi,x
 sbc #0
 sta QueueHi
 jmp P3Update
 IF * > $f700
 ERR
 ENDIF
