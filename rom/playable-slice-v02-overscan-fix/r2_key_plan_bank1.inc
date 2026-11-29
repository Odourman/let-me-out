; Five-row R2 gameplay service, staged in F6 logic bank (bank 1).
; This program runs after the video bank has sorted all objects.
; The original four NPC/P0 masks remain untouched in the game source.
R2PlanEntry:
 lda KeyState
 cmp #1
 beq R2G1
 jmp R2PlanNo
R2G1:
 lda KeyX
 cmp #85
 beq R2G2
 jmp R2PlanNo
R2G2:
 lda PX
 cmp #60
 beq R2G3
 jmp R2PlanNo
R2G3:
 lda NX+3
 cmp #51
 beq R2G4
 jmp R2PlanNo
R2G4:
 lda Life+3
 cmp #255
 beq R2G5
 jmp R2PlanNo
R2G5:
 lda CapStart
 beq R2G6
 jmp R2PlanNo
R2G6:
 lda AssistObject
 beq R2G7
 jmp R2PlanNo
R2G7:
 lda Rendered
 and #40
 cmp #8
 beq R2G8
 jmp R2PlanNo
R2G8:
 lda PY
 clc
 adc #2
 cmp KeyY
 beq R2G9
 jmp R2PlanNo
R2G9:
 lda NY+3
 clc
 adc #4
 cmp KeyY
 beq R2G10
 clc
 adc #1
 cmp KeyY
 beq R2G10
 jmp R2PlanNo
R2G10:
 lda KeyY
 cmp #12
 bcs R2G11
 jmp R2PlanNo
R2G11:
 cmp #160
 bcc R2G12
 jmp R2PlanNo
R2G12:
 and #7
 cmp #1
 beq R2G13
 cmp #2
 beq R2G13
 jmp R2PlanNo
R2G13:
 ldx SortI
 bne R2G13a
 jmp R2PlanNo
R2G13a:
 cpx #6
 bcc R2G14
 jmp R2PlanNo
R2G14:
 dex
 lda QueueX,x
 sec
 sbc #3
 cmp NX+3
 beq R2G15
 jmp R2PlanNo
R2G15:
 lda QueueY,x
 sec
 sbc #80
 cmp KeyY
 bcc R2G16
 jmp R2PlanNo
R2G16:
 ; Append one guarded P1 double-retrigger at this real dropped key Y.
 inx
 lda KeyY
 clc
 adc #80
 sta QueueY,x
 lda #0
 sta QueueX,x
 lda #$1e
 sta QueueColor,x
 inx
 lda #0
 sta QueueY,x
 lda Rendered
 ora #32
 sta Rendered
 dec Omitted
 lda KeyY
 clc
 adc #86
 sta R2ResumeY
 lda #$18
 sta R2SetupP0
 ; Actual P0 original bitmap y-offsets 3..7, predecoded outside raster.
 lda #$7e
 sta R2P0Row0
 lda #$1e
 sta R2P0Row1
 lda #$3c
 sta R2P0Row2
 lda #$18
 sta R2P0Row3
 lda #$24
 sta R2P0Row4
 ; The SMALL_MALE 8x9 original bytes, with exact runtime KeyY-NY.
 lda KeyY
 sec
 sbc NY+3
 tay
 lda R2SmallMask,y
 asl
 sta R2SetupSM
 iny
 lda R2SmallMask,y
 asl
 sta R2SMRow0
 iny
 lda R2SmallMask,y
 asl
 sta R2SMRow1
 iny
 lda R2SmallMask,y
 asl
 sta R2SMRow2
 iny
 lda R2SmallMask,y
 asl
 sta R2SMRow3
 iny
 lda R2SmallMask,y
 asl
 sta R2SMRow4
 iny
 lda #0
 sta R2ShotRow0
 sta R2ShotRow1
 sta R2ShotRow2
 sta R2ShotRow3
 sta R2ShotRow4
 lda Shot
 beq R2PlanSuccess
 lda BLine
 sec
 sbc KeyY
 cmp #81
 bne R2ShotSkip0
 ldy #2
 sty R2ShotRow0
R2ShotSkip0:
 cmp #82
 bne R2ShotSkip1
 ldy #2
 sty R2ShotRow1
R2ShotSkip1:
 cmp #83
 bne R2ShotSkip2
 ldy #2
 sty R2ShotRow2
R2ShotSkip2:
 cmp #84
 bne R2ShotSkip3
 ldy #2
 sty R2ShotRow3
R2ShotSkip3:
 cmp #85
 bne R2ShotSkip4
 ldy #2
 sty R2ShotRow4
R2ShotSkip4:
R2PlanSuccess:
 lda #6
 sta R2Mode
 jmp VideoBank
R2PlanNo:
 lda #3
 sta R2Mode
 jmp VideoBank
R2SmallMask:
 byte $00,$00,$3c,$3c,$18,$7e,$18,$24,$00,$00,$00,$00
