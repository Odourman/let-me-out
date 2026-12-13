 IF AISTALL>=4
RefineProactive:
 lda Hunt
 beq RefineDefault
 tya
 lsr
 bcc RefineDefault
 lda NY,x
 clc
 adc CardinalY+12,y ; maximum existing stride, direction-only lookahead
 lsr
 lsr
 and #$fe
 tay
 jmp RefineRow
RefineDefault:
 jmp RefineOriginal
 ELSE
 IF AISTALL>=3
RefineRetry:
 lda Hunt
 beq RefineDefault
 lda TryDir
 lsr
 bcc RefineDefault
 lda TY
 lsr
 lsr
 and #$fe
 tay
 lda (MapPtr),y
 bmi RefineDefault
 jmp RefineRow
RefineDefault:
 jmp FRetry
 ELSE
; XVIII v2: bounded greedy vertical passage through a render-only band.
; All existing physical checks, stride, retry and quota remain unchanged.
; Preserve patrol, wall-follow memory and horizontal pursuit.
StallChoice:
 lda Hunt
 beq StallDefault
 lda TryDir
 lsr
 bcc StallDefault
 ldx Actor
 lda NDir,x
 bmi StallDefault
 lda PX
 sec
 sbc NX,x
 jmp StallAligned
StallDefault:
 jmp BZChooseOriginal
 ENDIF
 ENDIF
