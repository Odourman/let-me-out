 ORG $f7cf
FPairSpacing:
 cmp #16
 beq FPair16
 cmp #32
 beq FPair32
 cmp #64
 beq FPair64
 jmp FPairNext
FPair64:
 lda #4
 jmp FPairInstall
FPair16:
 lda #1
 jmp FPairInstall
FPair32:
 lda #2
 jmp FPairInstall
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
