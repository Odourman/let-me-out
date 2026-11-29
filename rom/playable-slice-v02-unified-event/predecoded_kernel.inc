; Bank 1. Page-aligned packets combine the horizontal phase and PF tail.
R2PlanReturn = $f99a
R2Start = $f4
R2End = $ee
R2ShotIndex = $de
R2PlayerRows = $ef
R2SMRows0 = QueueX+6
R2SMRows1 = QueueLo+6
R2SMRows2 = QueueHi+6
R2SMRows3 = QueueColor+6
R2SMRows4 = QueueFirst+6

SelectR2Packet:
 lda KeyX
 cmp #85
 beq R2SelectX85
 cmp #88
 bne R2RejectEarly
 ldx #3
 bne R2SelectY
R2SelectX85:
 ldx #0
R2SelectY:
 lda KeyY
 cmp #118
 beq R2SelectPF2
 cmp #142
 beq R2SelectPF1
 cmp #145
 bcc R2RejectEarly
 cmp #162
 bcs R2RejectEarly
 bcc R2SelectQueue
R2SelectPF2:
 inx
R2SelectPF1:
 inx
R2SelectQueue:
 cpx #4
 bcs R2RejectEarly
 lda NX+3
 cmp #58
 bcs R2CheckQueue
 cpx #0
 bne R2RejectEarly
 lda Shot
 bne R2RejectEarly
 ldx #4
 lda NX+3
 cmp #52
 bcc R2CheckQueue
 inx
 jmp R2CheckQueue
R2RejectEarly:
 jmp R2PlanReturn
R2CheckQueue:
 lda Life+3
 IF R2_EVENT=13
 bpl R2RejectEarly
 ELSE
 bpl R2Reject
 ENDIF
 stx SortJ+1
 ldy #3
 lda AssistRow
 beq R2CheckSlot
 lda AssistColor
 cmp #$1e
 IF R2_EVENT=13
 bne R2RejectEarly
 ELSE
 bne R2Reject
 ENDIF
 lda R2End
 sec
 sbc #3
 cmp AssistRow
 IF R2_EVENT=13
 bcc R2RejectEarly
 ELSE
 bcc R2Reject
 ENDIF
 dey
R2CheckSlot:
 lda QueueY,y
 bne R2TailPresent
 dey
R2TailPresent:
 lda QueueY,y
 beq R2Reject
 cmp R2End
 bcs R2Reject
 lda QueueX,y
 sec
 sbc #3
 cmp NX+3
 bne R2Reject
 iny
 lda QueueY,y
 beq R2SlotReady
 lda QueueColor,y
 cmp #$1e
 bne R2Reject
R2SlotReady:
 lda KeyY
 sec
 sbc #2
 cmp NY+3
 bcc R2Reject
 IF R2_EVENT=13
 ; The ordinary RESP1/setup path skips the queue check on its first glyph.
 ; Advance SM into its blank leading row when it would skip the event.
 dey
 lda R2End
 sec
 sbc QueueY,y
 cmp #2
 bcc R2Reject
 bne R2SetupSpaced
 lda KeyY
 sec
 sbc #2
 cmp NY+3
 bne R2Reject
 lda QueueY,y
 sec
 sbc #1
 sta QueueY,y
 lda #0
 sta QueueFirst,y
R2SetupSpaced:
 iny
 ENDIF
 ; Preserve the completed SM band at the return to the room kernel.
 ldx SortJ+1
 lda PacketPages,x
 sta SortJ+1
 lda #0
 sta SortJ
 sta QueueX,y
 sta QueueY+5
 lda KeyY
 clc
 adc #81
 sta R2Start
 sta QueueY,y
 adc #5
 sta R2End
 lda BLine
 sec
 sbc R2Start
 cmp #5
 bcc R2ShotReady
 lda #5
R2ShotReady:
 sta R2ShotIndex
R2Armed:
 jmp R2PlanReturn
R2Reject:
 jmp R2PlanReturn
PacketPages:
 byte $f7,$f8,$fa,$fb,$fc,$fd

 MAC R2Row
 sta WSYNC
 IF {6}=0
 ldx R2ShotIndex
 lda R2ShotTable+6*{1},x
 ELSE
 lda #0
 ENDIF
 sta ENAM0
 lda R2PlayerRows+{1}
 sta GRP0
 lda {2}
 IF {6}=0
 bit R2ShotIndex
 ELSE
 nop
 nop
 IF {6}=2
 nop
 ENDIF
 ENDIF
 sta GRP1
 ldy #{3}
 ldx #1
 stx NUSIZ1
 sta RESP1
 IF {6}
 nop
 IF {6}=1
 nop
 ENDIF
 ENDIF
 ldx #$1e
 IF {4}
 bit R2ShotIndex
 ELSE
 nop
 ENDIF
 nop
 sta RESP1
 sty GRP1
 stx COLUP1
 IF {1}=0 && {5}
 ldx #8*({5}=2)
 ELSE
 nop
 ENDIF
 IF {4}=0
 nop
 ENDIF
 lda #0
 sta NUSIZ1
 lda #$0e
 sta COLUP1
 IF {1}=0 && {5}
 stx PF1
 IF {5}=2
 lda #0
 sta PF2
 ENDIF
 ENDIF
 IF ({1}=0 && {5}=0) || ({1}=1 && {5})
 lda #0
 sta NextQueueY
 ENDIF
 ENDM

 MAC R2Packet
 R2Row 0,R2SMRows0,$70,{1},{2},{3}
 R2Row 1,R2SMRows1,$50,{1},{2},{3}
 R2Row 2,R2SMRows2,$7e,{1},{2},{3}
 R2Row 3,R2SMRows3,$24,{1},{2},{3}
 R2Row 4,R2SMRows4,$04,{1},{2},{3}
 ldy R2End
 ldx #5
 jmp R2ExitSwitch
 ENDM

 ORG $f700
R2Kernel:
 R2Packet 0,0,0
 ORG $f800
R2KernelOnePF:
 R2Packet 0,1,0
 ORG $f900
R2ShotTable:
 byte 2,0,0,0,0,0
 byte 0,2,0,0,0,0
 byte 0,0,2,0,0,0
 byte 0,0,0,2,0,0
 byte 0,0,0,0,2,0
 ORG $f994
 include "event_switch.inc"
 ORG $fa00
R2KernelTwoPF:
 R2Packet 0,2,0
 ORG $fb00
R2Kernel88:
 R2Packet 1,0,0
 ORG $fc00
R2KernelSM46:
 R2Packet 0,0,1
 ORG $fd00
R2KernelSM52:
 R2Packet 0,0,2
