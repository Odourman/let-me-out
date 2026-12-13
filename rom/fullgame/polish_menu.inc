 IFNCONST AVHUD
AVHUD=0
 ENDIF
; Standalone menu kernel in the reclaimed bank-1 R2 area.
; All dynamic row bytes are transient; Best0..2 are disjoint queue tails.
MenuDL1=$91 ; inactive menu only, old NPC coordinates discarded by ResetGame
MenuDL2=$be
MenuDR0=$e5
MenuDR1=$ef
MenuDigit0=$89
MenuDigit1=$8a
MenuDigit2=$8b
MenuDigit3=$8c
MenuDigit4=$8d
MenuIndex=$8e
MenuStop=$8f
MenuHeight=$a5
 ORG $f700
PolishMenu:
 lda #0
 sta CTRLPF
 sta GRP0
 sta GRP1
 sta ENAM0
 sta ENAM1
 sta NUSIZ0
 sta NUSIZ1
 sta PF0
 sta PF1
 sta PF2
 sta HMCLR
 lda #$0e
 sta COLUPF
 lda #0
 sta MenuIndex
 lda ScoreBCD2
 sta MenuDigit0
 lda ScoreBCD1
 jsr MenuUnpackHi
 lda ScoreBCD0
 jsr MenuUnpackLo
 jsr MenuPrepareDigits
 lda #5
 sta MenuIndex
 lda Best2
 sta MenuDigit0
 lda Best1
 jsr MenuUnpackHi
 lda Best0
 jsr MenuUnpackLo
 jsr MenuPrepareDigits
MenuBlankWait:
 lda INTIM
 bne MenuBlankWait
 sta WSYNC
 sta VBLANK
 lda CapStart
 bmi MenuReady
 ldx #10
 jsr MenuBlankLines
 ldx #0
 lda #5
 ldy #4
 jsr MenuStatic
 ldx #5
 lda #10
 ldy #3
 jsr MenuStatic
 ldx #0
 lda #5
 jsr MenuDigits
 ldx #10
 lda #15
 ldy #3
 jsr MenuStatic
 ldx #5
 lda #10
 jsr MenuDigits
 ldx #15
 lda #20
 ldy #4
 jsr MenuStatic
 ldx #10
 jsr MenuBlankLines
 jmp MenuExit
MenuReady:
 ldx #40
 jsr MenuBlankLines
 ldx #20
 lda #25
 ldy #8
 jsr MenuStatic
 ldx #15
 lda #20
 ldy #8
 jsr MenuStatic
 ldx #54
 jsr MenuBlankLines
MenuExit:
 IF AVHUD
 jmp AVMenuExit
 ds 4,$ff
 ELSE
 sta WSYNC
 lda #$ff
 jmp GameBank
 ENDIF
MenuUnpackHi:
 pha
 and #15
 sta MenuDigit2
 pla
 lsr
 lsr
 lsr
 lsr
 sta MenuDigit1
 rts
MenuUnpackLo:
 pha
 and #15
 sta MenuDigit4
 pla
 lsr
 lsr
 lsr
 lsr
 sta MenuDigit3
 rts
 IF * > $f800
 ERR
 ENDIF
 IF F_HORIZONTAL
 include "f_pair_install.inc"
 ENDIF
 ORG $f800
 MAC MenuDigitRow
 ldx MenuDigit0
 lda HudNormLo{1},x
 lsr
 ldy MenuIndex
 sta MenuDL1,y
 ldx MenuDigit1
 lda HudRevLo{1},x
 asl
 sta Tile
 ldx MenuDigit2
 lda HudRevHi{1},x
 asl
 ora Tile
 sta MenuDL2,y
 ldx MenuDigit3
 lda HudRevHi{1},x
 asl
 sta MenuDR0,y
 ldx MenuDigit4
 lda HudNormHi{1},x
 lsr
 sta MenuDR1,y
 inc MenuIndex
 ENDM
MenuPrepareDigits:
 MenuDigitRow 0
 MenuDigitRow 1
 MenuDigitRow 2
 MenuDigitRow 3
 MenuDigitRow 4
 rts
 IF * > $f924
 ERR
 ENDIF
 IF F_FAIR
 include "f_select_4.inc"
 ENDIF
 IF IRP>=4
 include "irp_weight.inc"
 ENDIF
 include "arcade_hud_font1.inc"
 IF IRP=6
 include "irp_geometry.inc"
 ENDIF
 include "arcade_hud_font2.inc"
 ORG $fa00
MenuBlankLines:
 lda #0
MenuBlankLine:
 sta WSYNC
 sta PF0
 sta PF1
 sta PF2
 dex
 bne MenuBlankLine
 rts
MenuStatic:
 sta MenuStop
 sty MenuHeight
MenuStaticLine:
 sta WSYNC
 lda MenuL0,x
 sta PF0
 lda MenuL1,x
 sta PF1
 lda MenuL2,x
 sta PF2
 REPEAT 7
 nop
 REPEND
 lda MenuR0,x
 sta PF0
 lda MenuR1,x
 sta PF1
 lda MenuR2,x
 sta PF2
 dey
 bne MenuStaticLine
 inx
 ldy MenuHeight
 cpx MenuStop
 bne MenuStaticLine
 ; End on one counted black transition line, caller prepares next block.
 sta WSYNC
 lda #0
 sta PF0
 sta PF1
 sta PF2
 rts
MenuDigits:
 sta MenuStop
 ldy #8
MenuDigitLine:
 sta WSYNC
 lda #0
 sta PF0
 lda MenuDL1,x
 sta PF1
 lda MenuDL2,x
 sta PF2
 REPEAT 7
 nop
 REPEND
 lda MenuDR0,x
 sta PF0
 lda MenuDR1,x
 sta PF1
 lda #0
 sta PF2
 dey
 bne MenuDigitLine
 inx
 ldy #8
 cpx MenuStop
 bne MenuDigitLine
 sta WSYNC
 lda #0
 sta PF0
 sta PF1
 sta PF2
 rts
 IF * > $fb00
 ERR
 ENDIF
 IF F_FAIR
 include "f_row_ptr.inc"
 ENDIF
 IF MUSIC_V4
 include "music_v4.inc"
 ENDIF
 IF F_FAIR
 include "f_third.inc"
 ENDIF
 IF IRP>=3
 include "irp_phase.inc"
 ENDIF
 include "polish_menu_data.inc"
 IF F_FAIR
 include "f_rank.inc"
 ENDIF
 IF D3_PLANNER
 IF IRP>=3
 include "irp_rank.inc"
 IF AVHUD
 ORG $fce6
AVMenuExit:
 IF SCOREFLOOR
 ; Inactive menu uses C7/F7 as digit scratch; restore absolute P=S.
 lda ScoreBCD0
 sta Life+4
 lda ScoreBCD1
 sta BridgeX
 lda ScoreBCD2
 sta XVSign
 ELSE
 lda #0
 sta Life+4
 sta BridgeX
 sta XVSign
 ENDIF
 sta WSYNC
 lda #$ff
 jmp GameBank
 IF * > $fd00
 ERR
 ENDIF
 ENDIF
 ENDIF
 include "d3_assist.inc"
 ENDIF
 include "arcade_hud_font3.inc"
 IF IRP=6
 include "irp_shapes.inc"
 ENDIF

