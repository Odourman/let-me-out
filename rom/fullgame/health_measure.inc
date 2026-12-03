; HEALTH test-only: small original masks have two leading zero rows.
; Their logical origin and all nine source rows remain unchanged.
 ORG $fa9a
HealthMeasureSetup:
 ldy NY,x
 lda Life,x
 bpl HealthMeasureReady
 lda NDir,x
 and #8
 beq HealthMeasureReady
 iny
 iny
HealthMeasureReady:
 lda SetupTable,y
 rts
 IF * > $faad
 ERR
 ENDIF
