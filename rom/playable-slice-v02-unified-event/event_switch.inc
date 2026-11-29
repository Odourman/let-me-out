; Mirror bank hops through these paired instruction addresses.
R2PlanSwitch = $f994
R2PlanReturn = $f99a
 IF LOGIC
 ds 3,0
 jmp SelectR2Packet
 sta $fff6
 ds 3,0
 ELSE
 sta $fff7
 ds 3,0
 ds 3,0
 jmp SelectDoorKernel
 ENDIF
R2EnterSwitch:
 IF LOGIC
 ds 3,0
 jmp (SortJ)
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
