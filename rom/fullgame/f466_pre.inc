 IF F466>=2
; A staged exact target scan. NDir+4 stores low five bits of best hit code
; (31=no hit), upper three bits = number of actors still to inspect.
; All actor/target side effects remain in the wall-first overscan routine.
F466PreShot:
 lda #0
 sta NDir+4
 lda Shot
 beq F466PreDone
 ; Valid in-screen renderer X bounds justify the reserved epilogue envelope.
 lda BX
 cmp #160
 bcs F466PreDone
 lda P0InitialX
 cmp #160
 bcs F466PreDone
 lda QueueX
 cmp #160
 bcs F466PreDone
 bit $0285
 bmi F466PreDone
 lda INTIM
 cmp #18
 bcc F466PreDone
 lda #31
 sta MapSavedY
 lda #3
 sta Retry
 lda #$80
 sta TryDir
 ldx Direction
 lda BX
 clc
 adc Dx,x
 clc
 adc #3
 sta Tile
 lda BY
 clc
 adc Dy,x
 clc
 adc #3
 tay
 jsr F466PathCalc
 inx ; -1 means completed, otherwise next index+1 = remaining count
 txa
 asl
 asl
 asl
 asl
 asl
 ora MapSavedY
 sta NDir+4
F466PreDone:
 jmp FinalPlanReturn
F466UsePath:
 lda NDir+4
 beq F466ColdPath
 cmp #32
 bcc F466ApplyPath
 and #31
 sta MapSavedY
 lda NDir+4
 lsr
 lsr
 lsr
 lsr
 lsr
 tax
 dex
 bpl F466Remaining
F466ColdPath:
 IF F466>=3
 ; Cheap exact descending prefix on Y for newly launched / uncached shots.
 lda BY
 clc
 adc #3
 tay
 ldx #3
F466ColdPrefix:
 tya
 sec
 sbc NY,x
 cmp #15
 bcc F466ColdFound
 dex
 bpl F466ColdPrefix
 stx MapSavedY
 rts
F466ColdFound:
 ELSE
 ldx #3
 ENDIF
 lda #31
 sta MapSavedY
F466Remaining:
 stx Retry
 lda #0
 sta TryDir
 jsr F464PathFirst
 lda MapSavedY
F466ApplyPath:
 cmp #31
 bne F466StorePath
 lda #255
F466StorePath:
 sta MapSavedY
 cmp #8
 bcs F466NoHit
 jmp F464Hit
F466NoHit:
 rts
 IF F47
F47PickupSound:
 ; Same event2 values and order as V4, no bank bridge.
 lda #$2c
 sta AudioTicks
 lda #12
 sta AUDC0
 lda #14
 sta AUDF0
 lda #6
 sta AUDV0
F47Pickup:
 ; Actual key pickup implies carrier dead. One full pair and one live in the other.
 lda Life
 and Life+1
 bpl F47Pair23
 lda Life+2
 ora Life+3
 bpl F47NoPreview
F47MarkPreview:
 lda PointsHi
 cmp #$ff
 bne F47PreviewNormal
 lda Points
 cmp #196
 bcc F47PreviewNormal
 jmp F47CapDelta ; carry is already set from CMP
F47PreviewNormal:
 lda #$60
 sta Life+4
F47NoPreview:
 rts
F47Pair23:
 lda Life+2
 and Life+3
 bpl F47NoPreview
 lda Life
 ora Life+1
 bmi F47MarkPreview
 rts
 ENDIF
 IF * > $f690
 ERR
 ENDIF
 ELSE
; End-of-planning only, before video consumes output. No logic is omitted.
; NDir+4 is the inactive fifth direction byte; init clears it and no actor uses it.
F466PreShot:
 lda #0
 sta NDir+4
 lda Shot
 beq F466PreDone
 bit $0285
 bmi F466PreDone
 lda INTIM
 cmp #20
 bcc F466PreDone
 ldx Direction
 lda BX
 clc
 adc Dx,x
 clc
 adc #3
 sta Tile
 lda BY
 clc
 adc Dy,x
 clc
 adc #3
 tay
 jsr F466PathCalc
 lda MapSavedY
 sta NDir+4
F466PreDone:
 jmp FinalPlanReturn
 IF * > $f690
 ERR
 ENDIF
 ENDIF
