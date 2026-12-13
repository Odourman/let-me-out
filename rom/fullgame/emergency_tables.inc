EmergencyCompare:
 cmp EmergencyOuter,y
 bcc EmergencyAdmit
 cmp EmergencyCenter,y
 bcc EmergencyReject
EmergencyAdmit:
 jmp BZChooseEnd
EmergencyReject:
 jmp EmergencyDefault
EmergencyOuter:
 byte 25,37,13,37
EmergencyCenter:
 byte 56,77,60,72
