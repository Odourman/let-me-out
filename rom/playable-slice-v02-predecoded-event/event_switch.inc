; F6 switches between these shared addresses.
R2EnterSwitch:
 IF LOGIC
 ds 3,0
 IF R2_EVENT=11
 jmp ($da)
 ELSE
 jmp R2Kernel
 ENDIF
 ELSE
 sta $fff7
 ds 3,0
 ENDIF
R2ExitSwitch:
 IF LOGIC
 sta $fff6
 ds 3,0
 ELSE
 ds 3,0
 jmp Room
 ENDIF
