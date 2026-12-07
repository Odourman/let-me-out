 ORG $fbb8
P3Update:
 ; age 0,1,2,3 encoded in low/high four-bit planes. Saturating
 ; increment each lane; clear both bits for actual selected actors.
 lda ChosenMask
 and #15
 tax
 cpx #15
 bne P3Inc
 lda #0
 sta Packed3Age
 rts
P3Inc:
 lda P3Keep,x
 sta AssistTry
 lda Packed3Age
 lsr
 lsr
 lsr
 lsr
 sta PlanMin ; old high plane, now low nibble
 ora Packed3Age
 asl
 asl
 asl
 asl
 sta PlanOrigin ; new high plane
 lda Packed3Age
 eor #255
 ora PlanMin
 and #15
 ora PlanOrigin
 and AssistTry
 sta Packed3Age
 rts
P3Keep:
 byte $ff,$ee,$dd,$cc,$bb,$aa,$99,$88,$77,$66,$55,$44,$33,$22,$11,$00
 IF * > $fc00
 ERR
 ENDIF
