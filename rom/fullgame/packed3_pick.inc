 ORG $fc96
P3Pick:
 IF PACKED3=4
 lda Packed3Rotor
 ELSE
 ldx FrameClock
 lda D3PriorityTable,x
 ENDIF
 and #3
 tax
 lda #4
 sta AssistTry
P3PickLoop:
 lda D3ActorBits,x
 bit PlanMin
 beq P3PickNext
 cpx PlanActor
 beq P3PickDone ; overdue baseline anchor wins the rotor tie
 bit ChosenMask
 bne P3PickNext
 lda Life,x
 bpl P3PickNext
 ldy NY,x
 IF PACKED3=1
 cpy PlanOrigin
 bne P3PickNext
 ELSE
 IF PACKED3>=3
 ; First P1 is positioned during VBLANK. Any complete band ending
 ; before the next event is legal, even if its Y differs.
 tya
 clc
 adc #9
 cmp QueueY+1
 bcc P3NewSetup
 bne P3PickNext
P3NewSetup:
 lda D3SetupTable,y
 sta QueueY
 ELSE
 ; Same setup and no later end (first slot, so no previous band).
 cpy PlanOrigin
 bcc P3SetupCheck
 bne P3PickNext
P3SetupCheck:
 lda D3SetupTable,y
 cmp QueueY
 bne P3PickNext
 ENDIF
 ENDIF
 ; Reinstall only the compatible first white P1 slot.
 lda NX,x
 sta QueueX
 sty PlanOrigin
 lda D3ActorBits,x
 ora ChosenMask
 ldy PlanActor
 eor D3ActorBits,y
 sta ChosenMask
 IF PACKED3=4
 txa
 clc
 adc #1
 and #3
 sta Packed3Rotor
 ENDIF
 jmp P3Install
P3PickNext:
 inx
 txa
 and #3
 tax
 dec AssistTry
 bne P3PickLoop
P3PickDone:
 IF PACKED3=4
 ldx PlanActor
 txa
 clc
 adc #1
 and #3
 sta Packed3Rotor
 ENDIF
 jmp P3Update
 IF PACKED3!=4
P3Start:
 ; InitRoom already clears C9 shadow history in both banks.
 ; Zero-history restart also harmless when no actor was rendered.
 lda LastDrawn
 bne P3StartReady
 sta Packed3Age
 IF PACKED3=4
 sta Packed3Rotor
 ENDIF
P3StartReady:
 jmp D3Plan
 ENDIF
 IF * > $fd00
 ERR
 ENDIF

