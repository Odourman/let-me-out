; First half of exact descending target scan, in formerly unused map slot.
F463ScanFirst:
 tya
 sec
 sbc NY+3
 cmp #9
 bcs F463Next3
 txa
 sec
 sbc NX+3
 cmp #8
 bcs F463Next3
 lda Life+3
 bpl F463Next3
 ldx #3
 jmp F463TargetHit
F463Next3:
F463Check2:
 tya
 sec
 sbc NY+2
 cmp #9
 bcs F463Next2
 txa
 sec
 sbc NX+2
 cmp #8
 bcs F463Next2
 lda Life+2
 bpl F463Next2
 ldx #2
 jmp F463TargetHit
F463Next2:
 jmp F463ScanLast
F463PrefixPrepare:
 lda BX
 clc
 adc #3
 sta Sound
 jmp F463Prefix
