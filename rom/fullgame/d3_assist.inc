; D3: exact active D2 assist path; generated shape addresses unchanged.
 ORG $fd00
D3AssistPlan:
 IF F_TAIL
 lda #1
 ldy PlanCount
 cpy #1
 beq F4AssistMinReady
 dey
 lda QueueY,y
 clc
 adc #4 ; keep P0 setup after previous P1 three-line event
F4AssistMinReady:
 sta PlanActor
 ENDIF
 IF F_CACHE_MISS
 lda Tmp
 ELSE
 ldx FrameClock
 IF F_MISS
 jsr F41MissPriority
 ELSE
 lda D3PriorityTable,x
 and #7
 ENDIF
 ENDIF
 clc
 adc #2
 cmp #NPCCount
 bcc D3AssistIdReady
 sbc #NPCCount
D3AssistIdReady:
 sta AssistId
 lda #NPCCount
 sta AssistTry
D3AssistScan:
 ldx AssistId
 lda D3ActorBits,x
 bit ChosenMask
 bne D3AssistReject
 lda Life,x
 bpl D3AssistReject
 jmp D3AssistCompare
D3AssistReject:
 jmp D3AssistNext
D3AssistCompare:
 lda NY,x
 clc
 adc #9
 cmp PY
 bcc D3AssistUpper
 ; Lower NPC: player and any yellow shot finish before the switch.
 ldy NY,x
 lda D3SetupTable,y
 IF F_TAIL
 cmp PlanActor
 bcc D3AssistReject
 ldy PlanCount
 sta QueueY,y
 ELSE
 beq D3AssistReject
 sta QueueY+1
 ENDIF
 lda PY
 clc
 adc #9
 IF F_TAIL
 cmp QueueY,y
 ELSE
 cmp QueueY+1
 ENDIF
 bcc D3AssistLowerShot
 beq D3AssistLowerShot
 bcs D3AssistReject
D3AssistLowerShot:
 lda Shot
 beq D3AssistLower
 lda BY
 IF F_TAIL
 cmp QueueY,y
 ELSE
 cmp QueueY+1
 ENDIF
 bcs D3AssistReject
D3AssistLower:
 lda NX,x
 IF F_TAIL
 sta QueueX,y
 ELSE
 sta QueueX+1
 ENDIF
 lda NDir,x
 lsr
 lsr
 and #7
 cmp #4
 bcc .GaitReady
 adc #1
.GaitReady:
 tay
 lda D3ShapeLo,y
 sec
 sbc NY,x
 IF F_TAIL
 sta AssistShape
 lda D3ShapeHi,y
 sbc #0
 ldy PlanCount
 sta QueueHi,y
 lda AssistShape
 sta QueueLo,y
 lda #$86
 sta QueueColor,y
 ELSE
 sta QueueLo+1
 lda D3ShapeHi,y
 sbc #0
 sta QueueHi+1
 lda #$86 ; NPC P0 assist never reflected
 sta QueueColor+1
 ENDIF
 jmp D3AssistAccepted
D3AssistUpper:
 ; Upper NPC is drawn from VBLANK, then P0 returns to the player.
 ldy PY
 lda D3SetupTable,y
 IF F_TAIL
 cmp PlanActor
 bcc D3AssistNext
 ldy PlanCount
 sta QueueY,y
 ELSE
 beq D3AssistNext
 sta QueueY+1
 ENDIF
 lda NY,x
 clc
 adc #9
 IF F_TAIL
 cmp QueueY,y
 ELSE
 cmp QueueY+1
 ENDIF
 bcc D3AssistUpperShot
 beq D3AssistUpperShot
 bcs D3AssistNext
D3AssistUpperShot:
 lda Shot
 beq D3AssistUpperInstall
 IF F_TAIL
 lda QueueY,y
 ELSE
 lda QueueY+1
 ENDIF
 clc
 adc #2
 cmp BY
 bcc D3AssistUpperInstall
 beq D3AssistUpperInstall
 bcs D3AssistNext
D3AssistUpperInstall:
 lda PX
 IF F_TAIL
 sta QueueX,y
 lda P0Ptr
 sta QueueLo,y
 lda P0Ptr+1
 sta QueueHi,y
 lda P0InitialColor
 ora #$80
 sta QueueColor,y
 ELSE
 sta QueueX+1
 lda P0Ptr
 sta QueueLo+1
 lda P0Ptr+1
 sta QueueHi+1
 lda P0InitialColor ; retain actual player phase for the return switch
 ora #$80
 sta QueueColor+1
 ENDIF
 lda NX,x
 sta P0InitialX
 lda #$06 ; white, no reflection
 sta P0InitialColor
 lda NDir,x
 lsr
 lsr
 and #7
 cmp #4
 bcc .GaitReadyUpper
 adc #1
.GaitReadyUpper:
 tay
 lda D3ShapeLo,y
 sec
 sbc NY,x
 sta P0Ptr
 lda D3ShapeHi,y
 sbc #0
 sta P0Ptr+1
D3AssistAccepted:
 IF F_MISS
 lda D3ActorBits,x
 ora ChosenMask
 sta ChosenMask
 ENDIF
 inc PlanCount
 rts
D3AssistNext:
 inc AssistId
 lda AssistId
 cmp #NPCCount
 bcc D3AssistContinue
 lda #0
 sta AssistId
D3AssistContinue:
 dec AssistTry
 beq D3AssistReturn
 jmp D3AssistScan
D3AssistReturn:
 rts

 include "d3_plan_data.inc"
 IF * > $fe99
 ERR
 ENDIF
