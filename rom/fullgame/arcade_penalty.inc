 ORG $fb6e
 IF F47
 IF SCOREFLOOR
; Compare absolute packed decimal P to 65535, lexicographically with borrow.
SFCapCheck:
 cld
 lda #$35
 cmp Life+4
 lda #$55
 sbc BridgeX
 lda #6
 sbc XVSign
 bcc SFCapOver
 rts
SFCapOver:
 jmp SFCap
 ds $fb84-*,0
 ELSE
 IF XV
XVPreview:
 jsr F47CountAlive
 lda KeyState
 cmp #2
 bne XVIndex
 iny
 iny
XVIndex:
 jmp XVCompute
 ELSE
F47Subtract60:
 sed
 sec
 lda ScoreBCD0
 sbc #$60
 sta ScoreBCD0
 lda ScoreBCD1
 sbc #0
 sta ScoreBCD1
 lda ScoreBCD2
 sbc #0
 sta ScoreBCD2
 cld
 rts
 ENDIF ; XV
 ENDIF ; SCOREFLOOR
 ELSE
ArcadeBCDSubtract:
 sed
 sec
 lda ScoreBCD0
 sbc #$30
 sta ScoreBCD0
 lda ScoreBCD1
 sbc #0
 sta ScoreBCD1
 lda ScoreBCD2
 sbc #0
 sta ScoreBCD2
 cld
 rts
 ENDIF ; F47
 IF FINAL_ARCADE
 include "final_rules.inc"
 ENDIF
