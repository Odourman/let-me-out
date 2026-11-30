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
R2PreX = QueueLo+5
R2PreP0 = QueueHi+5
R2NextP0 = QueueColor+5

SelectR2Packet:
 lda NDir+3
 and #$0c
 cmp #8
 bne R2RejectEarly
 IF R2_EVENT=17
 lda AssistRow
 beq R2SelectWithoutAssist
 jsr R2LoadFloorPlayer
 bcc R2RejectEarly
R2SelectWithoutAssist:
 ENDIF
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
 IF R2_EVENT>=13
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
 IF R2_EVENT>=13
 bne R2RejectEarly
 ELSE
 bne R2Reject
 ENDIF
 lda R2End
 sec
 sbc #3
 cmp AssistRow
 IF R2_EVENT>=13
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
 IF R2_EVENT>=14
 dey
 lda R2End
 sec
 sbc QueueY,y
 cmp #2
 bcc R2Reject
 bne R2UseOrdinary
 jmp R2PlanPredecessor
R2UseOrdinary:
 iny
 ENDIF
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
PacketPages:
 byte $f7,$f8,$fa,$fb,$fc,$fd
 IF ARCADE && BOOT_ONLY
 include "arcade_hud_font1.inc"
 ENDIF
 ORG $f994
 include "event_switch.inc"
 IF ARCADE && BOOT_ONLY
 include "arcade_hud_font2.inc"
 ENDIF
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

 IF R2_EVENT>=14
 ORG $fe00
R2Predecessor:
 sta WSYNC
 lda R2PreP0
 sta GRP0
 lda.w R2PreX
 sec
R2PreCoarse:
 sbc #15
 bcs R2PreCoarse
 eor #7
 asl
 asl
 asl
 asl
 sta HMP1
 sta RESP1
 lda #0
 sta GRP1
 sta ENAM0
 sta WSYNC
 sta HMOVE
 lda R2NextP0
 sta GRP0
 lda #$0e
 sta COLUP1
 lda #$3c
 sta GRP1
 ldx #0
 stx NUSIZ1
 ; R2 glyphs are timed from their own WSYNC, with no extra beam row.
 jmp R2KernelSM46

R2PlanPredecessor:
 ; Only the measured SM46 idle-assist path uses this prototype.
 ldx SortJ+1
 cpx #4
 bne R2PreReject
 lda AssistRow
 ora Shot
 bne R2PreReject
 lda KeyY
 sec
 sbc #2
 cmp NY+3
 bne R2PreReject
 lda QueueX,y
 sec
 sbc #30
 sta R2PreX
 lda KeyY
 sec
 sbc #1
 sbc PY
 tax
 lda #0
 cpx #9
 bcs R2SaveSetupP0
 lda R2PlayerMask,x
R2SaveSetupP0:
 sta R2PreP0
 inx
 lda #0
 cpx #9
 bcs R2SaveNextP0
 lda R2PlayerMask,x
R2SaveNextP0:
 sta R2NextP0
 lda QueueY,y
 sta R2Start
 lda KeyY
 clc
 adc #86
 sta R2End
 lda #0
 sta QueueX,y
 sta SortJ
 sta QueueY+5
 lda #>R2Predecessor
 sta SortJ+1
R2PreArmed:
 jmp R2PlanReturn
R2PreReject:
 jmp R2PlanReturn
R2PlayerMask:
 byte $3c,$7e,$18,$7e,$1e,$3c,$18,$24,$42
 IF R2_EVENT=17
R2LoadFloorPlayer:
 lda PY
 cmp #151
 bne R2NoFastP0
 lda KeyY
 cmp #153
 bne R2NoFastP0
 lda R2PlayerMask+3
 sta R2PlayerRows
 lda R2PlayerMask+4
 sta R2PlayerRows+1
 lda R2PlayerMask+5
 sta R2PlayerRows+2
 lda R2PlayerMask+6
 sta R2PlayerRows+3
 lda R2PlayerMask+7
 sta R2PlayerRows+4
 sec
 rts
R2NoFastP0:
 clc
 rts
 ENDIF
 ENDIF

 IF ARCADE && BOOT_ONLY
 include "arcade_hud_font3.inc"
 ENDIF
