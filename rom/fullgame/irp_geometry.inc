 ORG $f988
; Only change rank if all live slots have the same interval and no P0 assist
; is physically possible in that band. This proves identical P1 capacity.
IRPGeometry:
 lda IRPRank,x
 tax
 lda NY,x
 sta ReserveStart
 clc
 adc #9
 cmp PY
 bcc IRPGeometryFail
 lda PY
 clc
 adc #9
 cmp Candidates,x
 bcc IRPGeometryFail
 beq IRPGeometryFail
 jmp IRPShapeCheck
IRPGeometryFail:
 jmp IRPUseBase
 IF * > $f9ac
 ERR
 ENDIF
