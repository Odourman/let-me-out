; Bank0 unused tail, never entered by renderer. TY is dead after the
; horizontal dominance guard and is overwritten by PrepareEvent's DelayPtr.
; X=actor, Y=direction encoding, $de=current Y+9,
; MapSavedY=actual proposed endpoint+9. TY is existing scratch.
 ORG $ff09
CorridorEntry:
 sty TY
 lda NX,x
 cmp #77
 bcc CorridorFolded
 lda #152
 sbc NX,x
CorridorFolded:
 ldy RoomNumber
 cmp #4
 bcc CorridorReject
 cmp #77
 bcs CorridorReject
 jmp CorridorClassify
 ORG $ff23
CorridorReturn:
 sta $fff8 ; next PC $ff26 in map service jumps to EmergencyPeerSetup
 ORG $ff26
CorridorClassify:
 cmp CorridorOuter,y
 bcc CorridorDone
 cmp CorridorCenter,y
 bcs CorridorDone
 cmp CorridorMiddle,y
 bcc CorridorClass
 tya
 ora #4
 tay
CorridorClass:
 lda PY
 clc
 adc #9
 cmp $de
 bcs CorridorDown
 cmp MapSavedY
 bcc CorridorLow
 lda MapSavedY
CorridorLow:
 tax
 lda $de
 jmp CorridorOrdered
CorridorDown:
 cmp MapSavedY
 bcs CorridorHigh
 lda MapSavedY
CorridorHigh:
 ldx $de
CorridorOrdered:
 ; A=highest anchor+9, X=lowest anchor+9.
 cmp #169
 bcs CorridorReject
 cpx #17
 bcc CorridorReject
 cmp CorridorBlock1Start,y
 bcc CorridorDone
 ; Test the high end against both starts before transferring low X.
 ; If above the second band, B2End implies B1End as well.
 cmp CorridorBlock2Start,y
 bcc CorridorMiddleBand
 jmp CorridorLastBand
CorridorMiddleBand:
 txa
 cmp CorridorBlock1End,y
 bcs CorridorDone
CorridorReject:
 jmp CorridorRejectReturn
 IF * > $ff76
 ERR
 ENDIF
