; Non-raster test-only guard, in bank0 unused gaps. No stack push.
 ORG $ff09
RGFail:
 clc
 jmp RGReturn
RGPass:
 sec
 jmp RGReturn
RGDown:
 lda PY
 sec
 sbc #20
 bcc RGFail
 cmp NY,x
 bcc RGFail
 cmp TY
 bcc RGFail
 jmp RGRay
 IF * > $ff23
 ERR
 ENDIF
 ORG $ff23
RGReturn:
 sta $fff8
 ORG $ff26
RGScan:
 ldx Actor
 lda NX,x
 sta Tmp
 ldy #$ff
 ldx #3
RGLoop:
 cpx Actor
 beq RGNext
 lda Life,x
 beq RGNext
 bpl RGFail
 cpy #$ff
 bne RGFail
 txa
 tay
RGNext:
 dex
 bpl RGLoop
 tya
 bmi RGFail
 tax
 lda NX,x
 sec
 sbc Tmp
 clc
 adc #7
 cmp #15
 bcc RGFail
 lda NY,x
 sta TY
 ldx Actor
 lda TryDir
 cmp #1
 beq RGDown
 ; Up: both below player, even after max 4px movement.
 lda PY
 clc
 adc #20
 bcs RGFail
 cmp NY,x
 bcs RGFail
 cmp TY
 bcs RGFail
 jmp RGRay
 IF * > $ff76
 ERR
 ENDIF
