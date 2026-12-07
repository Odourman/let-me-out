; D3: identical P0/assist/fine-delay output; page-contained position lookup.
 ORG $f61c
D3PlanFinish:
 ; Default permanent player ownership. P0 assist is only considered if
 ; exactly one P1 slot was selected, so no simultaneous reposition event.
 lda PX
 sta P0InitialX
 ; Stage P0-only color: bit 3 is REFP0; real color restored by video.
 IF F43
 IF F45
 lda RoomDone
 cmp #3
 bcc F45Living
 jmp F45PlayerDeath
F45Living:
 ENDIF
 lda Aim
 and #4
 asl
 ora #$16
 sta P0InitialColor
 ldx #0
 lda Pressed
 beq F43WalkPose
 lda Aim
 and #3
 cmp #3
 bcc F43FireIndex
 lda #0
F43FireIndex:
 tax
 jmp F43PoseReady
F43WalkPose:
 lda NY+4
 beq F43PoseReady
 ldx #1
 bit Aim
 bpl F43PoseReady
 inx
F43PoseReady:
 sec
 lda F43PoseLo,x
 sbc PY
 sta P0Ptr
 lda F43PoseHi,x
 sbc #0
 sta P0Ptr+1
 ELSE
 lda #$16
 bit Aim
 bpl D3PlayerPhaseReady
 ora #8
D3PlayerPhaseReady:
 sta P0InitialColor
 sec
 lda #<D3PlayerMaskAddress
 sbc PY
 sta P0Ptr
 lda #>D3PlayerMaskAddress
 sbc #0
 sta P0Ptr+1
 ENDIF
F45PlayerReady:
 lda PlanCount
 cmp #1
 IF F_TAIL
 bne F4TailTest
 ELSE
 bne D3PlanSentinel
 ENDIF
 IF F_HORIZONTAL
 jsr FPair
 ENDIF
 jsr D3AssistPlan
 IF F_TAIL
 jmp D3PlanSentinel
F4TailTest:
 cmp #2
 bcc D3PlanSentinel
 cmp #4
 bcs D3PlanSentinel
 lda Shot
 bne D3PlanSentinel ; multi-event P0 prime assumes no active projectile
 lda INTIM
 cmp #21
 bcc D3PlanSentinel
 jsr D3AssistPlan
 ENDIF
D3PlanSentinel:
 IF F_MISS
 IF F48=2
 ; Keep last nonempty NPC service across a key-only frame (includes dying actors).
 lda ChosenMask
 and #15
 beq F48KeepLast
 sta LastDrawn
F48KeepLast:
 ELSE
 lda ChosenMask
 sta LastDrawn
 ENDIF
 ENDIF
 ldy PlanCount
 lda #255
 sta QueueY,y
 lda #0
 sta FineQueue,y
 sta DelayQueue,y
 IF F_TAIL
 sta QueueColor,y ; safe sentinel type
 ENDIF
 ; All candidate bytes are now dead; reuse the candidate list for delay.
 dey
 bmi D3PlanDone
D3PlanPosition:
 ldx QueueX,y
 lda D3PositionTable,x
 tax
 and #$f0
 sta FineQueue,y
 txa
 and #15
 sta DelayQueue,y
 dey
 bpl D3PlanPosition
D3PlanDone:
 IF F_AI
 jmp FPrepBridge
 ELSE
 jmp D3FinalPlanReturn
 ENDIF



 IF F43
F43PoseLo:
 byte <D3PlayerMaskAddress,<D3PlayerRun0Address,<D3PlayerRun1Address
F43PoseHi:
 byte >D3PlayerMaskAddress,>D3PlayerRun0Address,>D3PlayerRun1Address
 ENDIF
 IF F45
F45PlayerDeath:
 lda #$46 ; reflection bit clear; actual COLUP0=$4e after OR #8
 sta P0InitialColor
 ldx #4
 lda RoomDone
 cmp #15
 bcc F45DeathShape
 ldx #10
F45DeathShape:
 sec
 lda D3ShapeLo,x
 sbc PY
 sta P0Ptr
 lda D3ShapeHi,x
 sbc #0
 sta P0Ptr+1
 jmp F45PlayerReady
 ENDIF
 IF F48=2
F48Next:
 byte 255,1,2,255,3,255,255,255,0,255,255,255,255,255,255,255
 ENDIF
 IF * > $f700
 ERR
 ENDIF
