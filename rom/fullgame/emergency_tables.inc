; Whole column clearance from frozen mirrored maps; then physical peer guard.
EmergencyCompare:
 cmp EmergencyOuter,y
 bcc EmergencyColumnClear
 cmp EmergencyCenter,y
 bcc EmergencyReject
EmergencyColumnClear:
 lda Hunt
 beq EmergencyReject
 lda NDir,x
 bmi EmergencyReject
 jmp EmergencyPeerSetup
EmergencyReject:
 jmp BZPrepDone
