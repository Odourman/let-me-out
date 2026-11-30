 IF FLEX && ROOM_VIDEO && UNIFIED
FlexSetup:
 sta WSYNC
 lda #0
 sta GRP1
 lda #1
 sta NUSIZ1
 lda QueueLo,x
 sta P1Ptr
 lda QueueHi,x
 sta P1Ptr+1
 jmp FlexPark
 ds 2,0
 ELSE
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
 ENDIF
