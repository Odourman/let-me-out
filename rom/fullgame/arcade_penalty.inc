 ORG $fb6e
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
 IF FINAL_ARCADE
 include "final_rules.inc"
 ENDIF
