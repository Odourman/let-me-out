 ORG $fc96
FPGuardMath:
 ; Unsigned 3*m-8 >= M, saturating above 255. m>=12.
 cmp $db
 bcc FPMinY
 tax
 lda $db
 bcs FPGuard
FPMinY:
 ldx $db
FPGuard:
 sta $d9
 stx $da
 asl
 bcs FPGuardOK
 sec
 sbc #8
 clc
 adc $d9
 bcs FPGuardOK
 cmp $da
 bcs FPGuardOK
 jmp FPrepBridge
FPGuardOK:
 inc PlanOrigin ; precomputed distance guard passed; bank2 consumes and clears
 jmp FPrepBridge
 IF * > $fd00
 ERR
 ENDIF
