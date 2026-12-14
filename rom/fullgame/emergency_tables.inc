EmergencyHorizontal:
 lda PX
 sec
 sbc NX,x
 bcs EmergencyAbsX
 eor #255
EmergencyAbsX:
 cmp TY
 bcs EmergencyReject
 jmp EmergencyPeer
EmergencyReject:
 jmp BZPrepDone
EmergencyBounds:
 cmp #152
 bcs EmergencyReject
 jmp EmergencyBudget
