; Bank 2 planner: visible kernel bank 3 enters via fixed $ffa1 stub.
; All scratch is dead after Schedule; do not touch simulation or call stack.
; Pair an already queued white NPC with an omitted live NPC or visible key.
; Range and PF-stability are ROM lookup predicates, not new movement limits.
 IF GENERAL
 ORG $f690
 ELSE
 IF FIVE
 ORG $f6a0
 ELSE
 ORG $f700
 ENDIF
 ENDIF
UnifiedPlanner:
 lda #255
 sta HPairSlot
 ; Keep a conservative timer reserve for the existing assist planner,
 ; positioning lines and FinishHorizontal. No partial event is installed.
 IF FIVE
 bit $0285
 bmi UnifiedDoneEarly
 ENDIF
 lda INTIM
 cmp #25
 bcc UnifiedDoneEarly
 lda AssistObject
 bne UnifiedDoneEarly
 lda Eligible
 cmp Rendered
 beq UnifiedDoneEarly
 lda Shot
 beq UnifiedTryKey
 lda BX
 cmp #32
 bcc UnifiedDoneEarly
UnifiedTryKey:
 ldy #5
 lda KeyState
 cmp #1
 bne UnifiedNextActor
 lda Rendered
 and #32
 bne UnifiedNextActor
 lda KeyX
 clc
 adc #3
 sta HPairX
 lda KeyY
 sta HPairY
 lda #5
 sta Tmp
 jmp UnifiedCheck
UnifiedDoneEarly:
 jmp UnifiedReturn
UnifiedNextActor:
 IF FIVE
 bit $0285
 bmi UnifiedDoneEarly
 ENDIF
 lda INTIM
 cmp #20
 bcc UnifiedDoneEarly
 dey
 bmi UnifiedDoneEarly
 lda Life,y
 bpl UnifiedNextActor
 lda UnifiedBits,y
 bit Rendered
 bne UnifiedNextActor
 lda NX,y
 clc
 adc #3
 sta HPairX
 lda NY,y
 sta HPairY
 lda NDir,y
 lsr
 lsr
 and #3
 sta Tmp
UnifiedCheck:
 ; Only exact NUSIZ spacings for this single dual-GRP packet.
 lda HPairX
 cmp #75
 bcc UnifiedNextActor
 IF FLEX
 cmp #146
 ELSE
 cmp #135
 ENDIF
 bcs UnifiedNextActor
 lda HPairY
 clc
 adc #89
 sta TY
 sty HPairActor
 ldx SortI
UnifiedSlot:
 dex
 bpl UnifiedSlotBody
 jmp UnifiedResume
UnifiedSlotBody:
 IF FIVE
 bit $0285
 bpl UnifiedTimerOK
 jmp UnifiedReturn
UnifiedTimerOK:
 ENDIF
 lda INTIM
 cmp #20
 bcs UnifiedSlotBudget
 jmp UnifiedReturn
UnifiedSlotBudget:
 lda QueueColor,x
 cmp #$0e
 bne UnifiedSlot
 lda HPairX
 sec
 sbc QueueX,x
 cmp #32
 beq UnifiedMedium
 cmp #64
 IF FLEX
 beq UnifiedWideCopy
 jmp FlexCandidate
UnifiedWideCopy:
 ELSE
 bne UnifiedSlot
 ENDIF
 lda #4
 bne UnifiedMode
UnifiedMedium:
 lda #2
UnifiedMode:
 sta TX
 ldy QueueX,x
 lda UnifiedXModes,y
 sta MinSetup
 and #8
 beq UnifiedTryPair
 ; Triple mode requires no shot in its own band. A visible key must
 ; already own a separate queue slot; hidden blink sentinel needs none.
 IF FIVE
 lda HPairActor
 cmp #5
 beq UnifiedTryPair
 lda KeyState
 cmp #1
 bne UnifiedThirdShot
 lda Rendered
 and #32
 beq UnifiedTryPair
UnifiedThirdShot:
 lda Shot
 beq UnifiedThirdBudget
 lda BY
 clc
 adc #81
 cmp QueueY,x
 bcc UnifiedThirdBudget
 sec
 sbc #1
 cmp TY
 bcc UnifiedTryPair
 beq UnifiedTryPair
UnifiedThirdBudget:
 ELSE
 ; A three-copy packet owns bridge scratch only with no key/shot.
 lda Shot
 bne UnifiedTryPair
 lda KeyState
 and #$7f
 cmp #1
 beq UnifiedTryPair
 ENDIF
 IF FIVE
 bit $0285
 bmi UnifiedTryPair
 ENDIF
 lda INTIM
 cmp #24
 bcc UnifiedTryPair
 stx SortJ
 lda TX
 cmp #4
 beq UnifiedThirdMiddle
 lda HPairX
 clc
 adc #32
 bne UnifiedThirdTarget
UnifiedThirdMiddle:
 lda HPairX
 sec
 sbc #32
UnifiedThirdTarget:
 sta Tile
 ldx #4
UnifiedThird:
 lda Life,x
 bpl UnifiedThirdNext
 lda UnifiedBits,x
 bit Rendered
 bne UnifiedThirdNext
 lda NY,x
 cmp HPairY
 bne UnifiedThirdNext
 lda NX,x
 clc
 adc #3
 cmp Tile
 bne UnifiedThirdNext
 stx Tile
 ldx SortJ
 lda TX
 cmp #4
 beq UnifiedThirdWide
 lda #6
 bne UnifiedThirdMode
UnifiedThirdWide:
 lda #$86
UnifiedThirdMode:
 sta TX
 bne UnifiedGeometry
UnifiedThirdNext:
 dex
 bpl UnifiedThird
 ldx SortJ
UnifiedTryPair:
 lda MinSetup
 and TX
 bne UnifiedGeometry
 IF GENERAL
 ; A medium white pair can use the calibrated triple path with
 ; an explicitly blank third copy. Do not steal shot/key ownership.
 lda MinSetup
 and #8
 beq UnifiedPairReject
 lda TX
 cmp #2
 bne UnifiedPairReject
 lda HPairActor
 cmp #5
 beq UnifiedPairReject
 lda Shot
 bne UnifiedPairReject
 lda KeyState
 and #$7f
 cmp #1
 beq UnifiedPairReject
 lda #$46
 sta TX
 bne UnifiedGeometry
UnifiedPairReject:
 ENDIF
 jmp UnifiedSlot
UnifiedGeometry:
 ldy QueueY,x
 ; Right first lit row must not precede first glyph. Allow one-row
 ; vertical skew in either direction when actual mask coverage permits.
 tya
 sec
 sbc #79
 cmp HPairY
 bcc UnifiedCheckEnd
 beq UnifiedCheckEnd
 jmp UnifiedSlot
UnifiedCheckEnd:
 lda QueueY,x
 clc
 adc #10
 cmp TY
 bcs UnifiedEndReady
 lda TY
UnifiedEndReady:
 sta MinSetup
 cmp UnifiedSafeEnd,y
 bcc UnifiedNextSlotCheck
 beq UnifiedNextSlotCheck
 jmp UnifiedSlot
UnifiedNextSlotCheck:
 lda Shot
 beq UnifiedCheckFollowing
 lda BY
 clc
 adc #80
 cmp QueueY,x
 beq UnifiedShotReject
 sec
 sbc #1
 cmp QueueY,x
 beq UnifiedShotReject
 clc
 adc #1
 cmp MinSetup
 beq UnifiedShotReject
 jmp UnifiedCheckFollowing
UnifiedShotReject:
 jmp UnifiedSlot
UnifiedCheckFollowing:
 lda MinSetup
 inx
 cpx SortI
 beq UnifiedAccept
 cmp QueueY,x
 IF GENERAL
 bcc UnifiedAccept
 jmp UnifiedPrevSlot
 ELSE
 bcs UnifiedPrevSlot
 ENDIF
UnifiedAccept:
 dex
 stx HPairSlot
 lda MinSetup
 sta HPairEnd
 lda TX
 IF FLEX
 cmp #7
 bne FlexCopyMode
 lda #$87
 sta HPairX
 jmp UnifiedSecond
FlexCopyMode:
 ENDIF
 and #7
 sta HPairX
 cmp #6
 bne UnifiedSecond
 IF GENERAL
 lda TX
 and #$40
 beq UnifiedActualThird
 lda UnifiedBlankPtr
 sta TriplePtr
 lda UnifiedBlankPtr+1
 sta TriplePtr+1
 jmp UnifiedSecond
UnifiedActualThird:
 ENDIF
 lda TX
 bmi UnifiedThirdOuter
 ldy Tile
 bpl UnifiedThirdBuild
UnifiedThirdOuter:
 ldy HPairActor
UnifiedThirdBuild:
 lda UnifiedBits,y
 ora Rendered
 sta Rendered
 dec Omitted
 lda NDir,y
 lsr
 lsr
 and #3
 tay
 sec
 lda UnifiedLo,y
 sbc HPairY
 sta TriplePtr
 lda UnifiedHi,y
 sbc #0
 sta TriplePtr+1
 lda TX
 bpl UnifiedSecond
 ldy Tile
 sty HPairActor
 lda NDir,y
 lsr
 lsr
 and #3
 sta Tmp
UnifiedSecond:
 ldy HPairActor
 lda UnifiedBits,y
 ora Rendered
 sta Rendered
 dec Omitted
 ldy Tmp
 sec
 lda UnifiedLo,y
 sbc HPairY
 sta HPairPtr
 lda UnifiedHi,y
 sbc #0
 sta HPairPtr+1
 lda #$0e
 cpy #5
 bne UnifiedColor
 lda #KeyColor
UnifiedColor:
 sta HPairActor
 jmp UnifiedReturn
UnifiedPrevSlot:
 dex
UnifiedRejectSlot:
 jmp UnifiedSlot
UnifiedResume:
 ldy HPairActor
 jmp UnifiedNextActor
 IF * > $f900
 ERR
 ENDIF
