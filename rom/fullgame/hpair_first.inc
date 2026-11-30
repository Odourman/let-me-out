 IF HKEY
HPairFirst:
 sta WSYNC
 sta HMOVE
 iny
 jmp HPairBody
 ELSE
 IF HRETRIG
HPairMark:
 lda ObjectBit,y
 ora Rendered
 sta Rendered
 dec Omitted
 rts
 ELSE
HPairFirst:
 sta WSYNC
 sta HMOVE
 iny
 jmp HPairBody
 ENDIF
 ENDIF
HPairHigh:
 lda ShapeHi,y
 sbc #0
 sta HPairPtr+1
 rts
