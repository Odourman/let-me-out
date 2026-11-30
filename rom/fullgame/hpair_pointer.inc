 IF HKEY
HPairSetPtr:
 lda #32
 ora Rendered
 sta Rendered
 dec Omitted
 ldy #5
 sec
 lda ShapeLo,y
 sbc KeyY
 sta HPairPtr
 lda ShapeHi,y
 sbc #0
 sta HPairPtr+1
 rts
 ELSE
HPairSetPtr:
 ldy HPairActor
 jsr HPairMark
 lda NY,y
 sta HPairX
 jsr GetShapeY
 tay
 sec
 lda ShapeLo,y
 sbc HPairX
 sta HPairPtr
 jmp HPairHigh
 ENDIF
