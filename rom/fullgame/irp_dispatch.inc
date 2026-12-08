; Integrated priority dispatch; existing reserve/sort and visible kernel unchanged.
 ORG $f3a0
IRPKeyReserve:
 ldy KeyY
 lda D3SetupTable,y
 sta Candidates+5
 lda #5
 sta Priority
 jmp D3ReservePriority
IRPPostKey:
 ; All four pruned: the baseline priority cannot install a living or dying slot.
 lda Candidates
 and Candidates+1
 and Candidates+2
 and Candidates+3
 cmp #255
 beq IRPNoLiving
 ldx FrameClock
 jsr F41MissPriority
 sta Priority
 jmp D3ReservePriority
 IF * > $f3c6
 ERR
 ENDIF
