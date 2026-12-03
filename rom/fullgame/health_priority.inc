; HEALTH test-only. Bank 1 hole, no new RAM, no stack frame.
; Separate key's 3-frame lighting cadence from survivor rotation.
; $ec/$ee are planner scratch, assigned before their first normal reads.
 ORG $f4df
HealthPriorityPick:
 lda KeyState
 cmp #1
 bne HealthPriorityDefault
 lda #0
 sta $ec
 ldx #4
HealthCountLoop:
 lda Life,x
 bpl HealthCountNext
 inc $ec
HealthCountNext:
 dex
 bpl HealthCountLoop
 lda $ec
 beq HealthPriorityDefault
 lda FrameClock
 ldy #0
 sec
HealthDivideThree:
 sbc #3
 bcc HealthThirdReady
 iny
 bne HealthDivideThree
HealthThirdReady:
 tya
 sec
HealthModuloLive:
 sbc $ec
 bcs HealthModuloLive
 adc $ec
 tay
 ldx #0
HealthFindLive:
 lda Life,x
 bpl HealthFindNext
 dey
 bmi HealthPrioritySelected
HealthFindNext:
 inx
 cpx #5
 bcc HealthFindLive
HealthPriorityDefault:
 lda FrameClock
 sec
HealthModuloFive:
 sbc #5
 bcs HealthModuloFive
 adc #5
 tax
HealthPrioritySelected:
 stx $dc
 stx $ee
 ldx FrameClock
 jmp $f6aa
 IF * > $f607
 ERR
 ENDIF
