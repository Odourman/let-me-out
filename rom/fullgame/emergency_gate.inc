; Only actual render veto on desired vertical hunt. Preserve patrol/wall memory.
EmergencyGate:
 ldx TryDir
 lda BZDirMask,x
 bit PlanOrigin
 beq EmergencyDefault
 lda Hunt
 beq EmergencyDefault
 ldx Actor
 lda NDir,x
 bmi EmergencyDefault
 jmp EmergencyColumn
EmergencyDefault:
 jmp BZChooseOriginal
