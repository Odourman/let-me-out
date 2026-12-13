 IF AISTALL>=4
RefineRow:
 lda (MapPtr),y
 bmi RefineRowDefault
 lsr
 lsr
 tay
 lda NX,x
 ldx #0
 cmp #77
 bcc RefineFolded
 inx
 eor #$ff
 adc #152
RefineFolded:
 jmp RefineCheck
RefineRowDefault:
 jmp RefineOriginal
 ELSE
 IF AISTALL>=3
RefineRow:
 lsr
 lsr
 tay
 ldx #0
 lda TX
 cmp #77
 bcc RefineFolded
 ldx #2
 eor #$ff
 clc
 adc #153
RefineFolded:
 jmp RefineCheck
 ELSE
; A,C carry the exact unsigned subtraction PX-NX. For legal in-screen
; positions the biased range below is equivalent to abs(dx)<=3.
; Do not relax separation near the player. Preserve original strict
; recovery outside the narrow direct-chase corridor. Continue rather than
; repeatedly reverse within an existing render overlap.
StallAligned:
 adc #3
 cmp #8
 bcs StallReturn
 lda PY
 sec
 sbc NY,x
 adc #15
 cmp #32 ; true iff abs(dy)<=15
 bcc StallReturn
 IF AISTALL=2
 jmp StallProgress
 ELSE
 jmp BZChooseEnd
 ENDIF
StallReturn:
 jmp BZChooseOriginal
 ENDIF
 ENDIF
