 ORG $f6db
; Unsigned modular test is exact for physical coordinates (difference within ±175).
; Carry clear: Chebyshev distance <=16. No state side effects.
IRPNear:
 lda NX,x
 sec
 sbc PX
 clc
 adc #16
 cmp #33
 bcs IRPNearDone
 lda NY,x
 sec
 sbc PY
 clc
 adc #16
 cmp #33
IRPNearDone:
 rts
 IF * > $f700
 ERR
 ENDIF
