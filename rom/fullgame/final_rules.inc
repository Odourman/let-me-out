; Shared packed mod-7/mod-5/mod-3 lookup. 256 exact byte inputs.
 ORG $fb84
FinalMod:
 tax
 bmi FinalModHigh
 lda FinalModLow,x
 rts
FinalModHigh:
 lda FinalModHi-128,x
 rts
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
 lda #$35
 sta ScoreBCD0
 lda #$55
 sta ScoreBCD1
 lda #6
 sta ScoreBCD2
 jmp ArcadeLifeCheck
 IF * > $fc00
 ERR
 ENDIF
