; Shared packed mod-7/mod-5/mod-3 lookup. 256 exact byte inputs.
 ORG $fb84
FinalMod:
 tax
 bmi FinalModHigh
 lda FinalModLow,x
 rts
FinalModHigh:
 IF EMERGENCY
 ; Packed mod(7,5,3) repeats every 105. Preserve all 128 high-input values.
 jmp DualModHigh
 nop
 ELSE
 lda FinalModHi-128,x
 rts
 ENDIF
FinalSpawnModulo:
 jsr FinalMod
 and #7
 tay
 rts
FinalCarrierModulo:
 jsr FinalMod
 lsr
 lsr
 lsr
 and #7
 rts
FinalNextRoom:
 lda RoomDone
 cmp #1
 bne FinalRoomDraw
 lda CapStart
 cmp #11
 bcs FinalRoomDraw
 inc CapStart
FinalRoomDraw:
 jsr Random
 cmp #255
 beq FinalRoomDraw
 jsr FinalMod
 lsr
 lsr
 lsr
 lsr
 lsr
 lsr
 cmp RoomNumber
 bcc FinalRoomSelected
 adc #0
FinalRoomSelected:
 sta RoomNumber
 rts
FinalMenuInput:
 lda INPT4
 bmi FinalMenuReleased
 lda Pressed
 bne FinalMenuWait
 jmp ResetGame
FinalMenuReleased:
 lda #0
 sta Pressed
FinalMenuWait:
 jmp SkipUpdate
FinalScoreCap:
 lda #255
 sta Points
 sta PointsHi
 IF F47
F47VisibleCap:
 ENDIF
 lda #$35
 sta ScoreBCD0
 lda #$55
 sta ScoreBCD1
 lda #6
 sta ScoreBCD2
 IF F47
 rts
 ELSE
 jmp ArcadeLifeCheck
 ENDIF
 IF CURVE_AUDIO
 ORG $fbed
CardinalX:
 byte 1,0,255,0,2,0,254,0,3,0,253,0,4,0,252,0
 ENDIF
 IF * > $fc00
 ERR
 ENDIF
