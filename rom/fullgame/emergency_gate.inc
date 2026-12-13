; Qualify immutable clear column before the exact physical peer scan.
EmergencyGate:
 ldx Quota
 lda NX,x
 cmp #77
 bcc EmergencyFolded
 lda #152
 sbc NX,x
EmergencyFolded:
 ldy RoomNumber
 jmp EmergencyCompare
EmergencySet:
 tya
 ora PlanOrigin
 sta PlanOrigin
 jmp BZPrepDone
