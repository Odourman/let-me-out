; 22 eight-line cells, same 176-line visible field as the rooms.
MenuKernel:
 lda #0
 sta CTRLPF
 sta GRP0
 sta GRP1
 sta ENAM0
 sta ENAM1
 sta PF0
 lda #$1e
 sta COLUPF
 ldx #0
 lda CapStart
 bmi MenuTitle
 ldx #22
 lda #44
 bne MenuEndSet
MenuTitle:
 lda #22
MenuEndSet:
 sta Tile
 ldy #8
MenuLine:
 sta WSYNC
 lda MenuL1,x
 sta PF1
 lda MenuL2,x
 sta PF2
 REPEAT 13
 nop
 REPEND
 lda MenuR1,x
 sta PF1
 lda MenuR2,x
 sta PF2
 dey
 bne MenuLine
 inx
 cpx Tile
 beq MenuFinish
 ldy #8
 bne MenuLine
MenuFinish:
 sta WSYNC
 lda #$ff
 jmp GameBank
 include "final_menu_data.inc"
