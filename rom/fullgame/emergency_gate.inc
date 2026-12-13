; VBLANK qualification, before the next original scheduled move.
EmergencyGate:
 lda PlanOrigin
 beq EmergencyPrepReject
 ldx Quota
 lda NX,x
 cmp #77
 bcc EmergencyFolded
 lda #152
 sbc NX,x
EmergencyFolded:
 ldy RoomNumber
 jmp EmergencyCompare
EmergencyPrepReject:
 jmp BZPrepDone
