 ORG $f7cf
FPairInstall:
 sta NUSIZ1
 lda NX,x
 cmp QueueX
 bcs FPairKeepAnchor
 sta QueueX
FPairKeepAnchor:
 lda D3ActorBits,x
 ora ChosenMask
 sta ChosenMask
 rts
 IF * > $f800
 ERR
 ENDIF
