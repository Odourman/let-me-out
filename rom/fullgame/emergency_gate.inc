; Prove vertical direction cannot become greedy after one player step
; if |dx| > |dy|+2 (conservative rounded magnitudes). No rendering exception is needed in that case.
EmergencyGate:
 ldx Quota
 lda NDir,x
 bmi EmergencyGateReject
 lda PY
 sec
 sbc Tmp
 bcs EmergencyAbsY
 eor #255
EmergencyAbsY:
 adc #4
 sta TY
 jmp EmergencyHorizontal
EmergencyGateReject:
 jmp BZPrepDone
