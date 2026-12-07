; Isolated C9 post-plan substitution, experimental only.
; Baseline D3Plan/FPair/D3Assist execute unchanged; LastDrawn is saved first.
; Four two-bit ages stored as low/high bitplanes, actual selected mask proxy.
; QueueLo+5 is never a selected object (at most five distinct P1/P0 slots);
; its lifetime must be qualified; no sixth actor and no extra stack page.
Packed3Age = QueueLo+5
Packed3Rotor = QueueHi+5
 ORG $f3f5
Packed3Adjust:
 ; Reserve ample VBLANK for original FPrep and pre-shot cache.
 ; Skip optional policy/age update if too late; no change to C9 timer gates.
 lda $0285
 bmi P3EarlyReturn
 lda INTIM
 cmp #24
 bcc P3EarlyReturn
 lda Packed3Age
 lsr
 lsr
 lsr
 lsr
 and Packed3Age
 and #15
 beq P3UpdateJump
 sta PlanMin ; mask of age=3 identities
 lda PlanCount
 beq P3UpdateJump
 IF PACKED3=1
 cmp #1
 bne P3UpdateJump
 ENDIF
 ; Exclude P0 assist (always final event) and NUSIZ copy (only on
 ; singleton original P1; pair+assist would also be excluded above).
 tay
 dey
 lda QueueColor,y
 bmi P3UpdateJump
 lda QueueColor
 cmp #$0e
 bne P3UpdateJump
 lda PlanCount
 cmp #1
 bne P3FindAnchor
 lda ChosenMask
 tax
 dex
 txa
 and ChosenMask
 bne P3UpdateJump
P3FindAnchor:
 ldx #3
P3AnchorLoop:
 lda D3ActorBits,x
 bit ChosenMask
 beq P3AnchorNext
 lda Life,x
 bpl P3AnchorNext
 lda NX,x
 cmp QueueX
 bne P3AnchorNext
 ldy NY,x
 lda D3SetupTable,y
 cmp QueueY
 beq P3AnchorFound
P3AnchorNext:
 dex
 bpl P3AnchorLoop
P3UpdateJump:
 jmp P3Update
P3EarlyReturn:
 rts
P3AnchorFound:
 IF PACKED3=3
 lda D3ActorBits,x
 bit PlanMin
 bne P3UpdateJump ; never displace an overdue baseline actor
 ENDIF
 stx PlanActor
 sty PlanOrigin
 jmp P3Pick
 IF * > $f460
 ERR
 ENDIF

