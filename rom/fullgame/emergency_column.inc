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
