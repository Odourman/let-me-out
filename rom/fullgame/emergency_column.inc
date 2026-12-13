; Entire vertical column is clear on immutable mirrored maps.
EmergencyColumn:
 lda NX,x
 cmp #77
 bcc EmergencyFolded
 lda #152
 sec
 sbc NX,x
EmergencyFolded:
 ldy RoomNumber
 jmp EmergencyCompare
; Second part of the reject dispatch fits the existing collision-table gap.
EmergencyDefaultAbove:
 cmp #10
 bne EmergencyDefaultHorizontal
 jmp BZStrictDown
EmergencyDefaultHorizontal:
 jmp BZHorizontal
