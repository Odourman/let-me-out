 IF ARCADE
 ORG $fb90
 ELSE
 ORG $fa6e
 ENDIF
FlexRightPlan:
 ldy Tmp
 lda UnifiedLo,y
 sec
 sbc HPairY
 sta Tile
 jsr FlexCarry
 bcc FlexRightReject
 lda HPairX
 sec
 sbc QueueX,x
 bcc FlexRightReject
 sec
 sbc #48
 bcc FlexRightReject
 cmp #25
 bcs FlexRightReject
 tay
 lda FlexCycles,y
 bmi FlexRightReject
 sec
 sbc HPairPtr
 bcc FlexRightReject
 cmp #1
 beq FlexRightReject
 tay
 lda FlexDelayLo,y
 sta FivePtr
 lda FlexDelayHi,y
 sta FivePtr+1
 lda #7
 sta TX
 jmp UnifiedGeometry
FlexRightReject:
 jmp UnifiedSlot
FlexCycles:
 byte 0,255,255,1,255,255,2,255,255,3,255,255,4,255,255,5,255,255,6,255,255,7,255,255,8
 IF ARCADE
 IF * > $fc00
 ERR
 ENDIF
 ELSE
 IF * > $fb00
 ERR
 ENDIF
 ENDIF
