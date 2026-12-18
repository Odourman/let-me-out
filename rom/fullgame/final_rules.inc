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
 IF P15
 ; F_FOUR uses high RNG bits, no FinalCarrierModulo call.
 ; Only predict a first valid FIRE using stable pins; no gameplay writes.
P15Predict:
 bit INPT4
 bpl P15CheckDir
P15PlanNear:
 jmp P15Plan
 ds $fb9f-*,0
 ELSE
FinalCarrierModulo:
 jsr FinalMod
 lsr
 lsr
 lsr
 and #7
 rts
 ENDIF
FinalNextRoom:
 lda RoomDone
 cmp #1
 bne FinalRoomDraw
 lda CapStart
 IF MODE_XXIII
 and #15
 ENDIF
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
 IF MODE_XXIII
 jmp ModeStartGame
 ELSE
 jmp ResetGame
 ENDIF
FinalMenuReleased:
 lda #0
 sta Pressed
FinalMenuWait:
 jmp SkipUpdate
 IF P15
 ; SCOREFLOOR never calls legacy FinalScoreCap.
 ; Match Gameplay input validity: active-high nibble 1,2,4..11.
P15CheckDir:
 lda SWCHA
 and #$f0
 cmp #$40
 bcc P15PlanNear
 cmp #$c0
 beq P15PlanNear
 cmp #$f0
 beq P15PlanNear
 jmp BZHunt
 ELSE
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
 ENDIF ; P15
 IF CURVE_AUDIO
 IF MODE_XXIII
 ORG $fbee
 ELSE
 ORG $fbed
 ENDIF
CardinalX:
 byte 1,0,255,0,2,0,254,0,3,0,253,0,4,0,252,0
 ENDIF
 IF * > $fc00
 ERR
 ENDIF
