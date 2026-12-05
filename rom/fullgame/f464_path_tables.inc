; Exact four-point masks: direction -1,0,+1; index (delta+3)&255.
; Earliest time 4+4*k, zero mask rejected before lookup.
F464XMask:
 byte 0,0,0,1,3,7,15,15,15,15,15,14,12,8,0,0,0,0,0,15,15,15,15,15,15,15,15,0,0,0,0,0,8,12,14,15,15,15,15,15,7,3,1,0,0,0,0,0
F464YMask:
 byte 0,0,0,1,3,7,15,15,15,15,15,15,14,12,8,0,0,0,0,15,15,15,15,15,15,15,15,15,0,0,0,0,8,12,14,15,15,15,15,15,15,7,3,1,0,0,0,0
F464XOffset:
 byte 16,16,16,16,0,0,0,0,32,32,32,32,16,16,16,16
F464YOffset:
 byte 16,0,32,16,16,0,32,16,16,0,32,16,16,0,32,16
F464HitTime:
 byte 0,4,8,4,12,4,8,4,16,4,8,4,12,4,8,4
F464PathFirst:
 ; First reject descending prefix that is outside the entire possible Y span.
 ; If all are absent, do not calculate directional tables at all. Any actor
 ; below the first candidate is checked exactly, without repeating the prefix.
 lda BY
 clc
 adc #3
 tay
 ldx #NPCCount-1
F464PrefixLoop:
 tya
 sec
 sbc NY,x
 cmp #15
 bcc F464PrefixPossible
 dex
 bpl F464PrefixLoop
 stx MapSavedY ; $ff: no hit on any point
 rts
F464PrefixPossible:
 iny
 sty Sound
 lda BX
 clc
 adc #3
 sta Tile
 ldy Direction
 lda F464XOffset,y
 sta TryDir
 lda F464YOffset,y
 sta Retry
 lda #$ff
 sta MapSavedY
F464PathLoop:
 lda Life,x
 bpl F464PathNext
 lda Tile
 sec
 sbc NX,x
 cmp #14
 bcs F464PathNext
 IF F465
 ora TryDir
 tay
 lda F464XMask,y
 beq F464PathNext
 sta Tmp
 lda Sound
 ; CMP #14 above established C=0; LDA/TAY/STA/BEQ do not change carry.
 sbc NY,x
 cmp #15
 bcs F464PathNext
 ora Retry
 tay
 lda F464YMask,y
 and Tmp
 ELSE
 ora TryDir
 sta Tmp
 lda Sound
 sbc NY,x
 cmp #15
 bcs F464PathNext
 ora Retry
 tay
 lda F464YMask,y
 beq F464PathNext
 ldy Tmp
 and F464XMask,y
 ENDIF
 beq F464PathNext
 tay
 lda F464HitTime,y
 sta Tmp
 txa
 eor #3
 ora Tmp
 cmp MapSavedY
 bcs F464PathNext
 sta MapSavedY
 cmp #8
 bcc F464PathHit
F464PathNext:
 dex
 bpl F464PathLoop
 rts
F464PathHit:
 jmp F464Hit
