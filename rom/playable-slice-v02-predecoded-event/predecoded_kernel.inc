; Bank 1 kernel in the free interval following LogicUpdate.
R2Start = $f4
R2End = $ee
R2ShotIndex = $de
R2PlayerRows = $ef
R2SMRows0 = $8d
R2SMRows1 = $8e
R2SMRows2 = $8f
R2SMRows3 = $a7
R2SMRows4 = $a8

 MAC R2Row
 sta WSYNC
 IF (R2_EVENT=9 || R2_EVENT=10)
 ldx R2ShotIndex
 lda R2ShotTable+6*{1},x
 ELSE
 lda #0
 ENDIF
 sta ENAM0
 lda R2PlayerRows+{1}
 sta GRP0
 lda {2}
 IF (R2_EVENT=9 || R2_EVENT=10)
 bit R2ShotIndex
 ELSE
 nop
 nop
 nop
 ENDIF
 sta GRP1
 ldy #{3}
 ldx #1
 stx NUSIZ1
 IF (R2_EVENT!=9 && R2_EVENT!=10)
 nop
 ENDIF
 sta RESP1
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
 IF {1}=0 && (R2_EVENT=7 || R2_EVENT=10)
 ldx #8
 ELSE
 IF {1}=0 && R2_EVENT=8
 ldx #0
 ELSE
 nop
 ENDIF
 ENDIF
 IF {4}=0
 nop
 ENDIF
 lda #0
 sta NUSIZ1
 lda #$0e
 sta COLUP1
 IF {1}=0 && (R2_EVENT=7 || R2_EVENT=8 || R2_EVENT=10)
 stx PF1
 IF R2_EVENT=7 || R2_EVENT=10
 lda #0
 sta PF2
 ENDIF
 ENDIF
 IF ({1}=0 && (R2_EVENT=6 || R2_EVENT=9 || R2_EVENT=11)) || ({1}=1 && (R2_EVENT=7 || R2_EVENT=8 || R2_EVENT=10))
 lda #0
 sta NextQueueY
 ENDIF
 ENDM
 IF R2_EVENT=11
 ORG $f700
 ENDIF
R2Kernel:
 R2Row 0,R2SMRows0,$70,0
 R2Row 1,R2SMRows1,$50,0
 R2Row 2,R2SMRows2,$7e,0
 R2Row 3,R2SMRows3,$24,0
 R2Row 4,R2SMRows4,$04,0
 ldy R2End
 ldx #5
 jmp R2ExitSwitch

 IF (R2_EVENT=9 || R2_EVENT=10)
 ALIGN 256
R2ShotTable:
 byte 2,0,0,0,0,0
 byte 0,2,0,0,0,0
 byte 0,0,2,0,0,0
 byte 0,0,0,2,0,0
 byte 0,0,0,0,2,0
 ENDIF

 IF R2_EVENT=11
 ORG $f9a0
 include "event_switch.inc"
 ORG $fa00
R2Kernel88:
 R2Row 0,R2SMRows0,$70,1
 R2Row 1,R2SMRows1,$50,1
 R2Row 2,R2SMRows2,$7e,1
 R2Row 3,R2SMRows3,$24,1
 R2Row 4,R2SMRows4,$04,1
 ldy R2End
 ldx #5
 jmp R2ExitSwitch

 ENDIF
