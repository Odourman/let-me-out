; Call only after a genuine desired vertical veto; keep strict recovery
; and horizontal fallback identical to original on rejected exceptions.
EmergencyGate:
 ldx Actor
 lda Hunt
 beq EmergencyDefault
 lda NDir,x
 bmi EmergencyDefault
 jmp EmergencyColumn
EmergencyDefault:
 lda PlanOrigin
 cmp #5
 bne EmergencyDefaultAboveJump
 jmp BZStrictUp
EmergencyDefaultAboveJump:
 jmp EmergencyDefaultAbove
