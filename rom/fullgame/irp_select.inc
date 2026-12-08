; On a key-off frame only, select among living candidates before reserving.
; Dying actors always use the C9 decision path. No new RAM for variant 2:
; the two otherwise-unused high bits of LastDrawn carry the service rotor.
 ORG $f3f5
IRPNoLiving:
 jmp D3PlanRefineDone
 IF IRP>=2
IRPKeyOff:
 ldx #3
 IF IRP>=3
 lda #0
 sta PlanMin
 ENDIF
IRPCheckDeath:
 lda Life,x
 beq IRPInactive
 bpl IRPUseBase
IRPInactive:
 IF IRP>=3
 asl
 rol PlanMin
 ENDIF
 dex
 bpl IRPCheckDeath
 IF IRP=2
 lda LastDrawn
 rol
 rol
 rol
 and #3
 tax
 ldy #4
IRPServiceScan:
 lda Life,x
 bmi IRPServiceFound
 inx
 txa
 and #3
 tax
 dey
 bne IRPServiceScan
 jmp IRPUseBase
IRPServiceFound:
 txa
 tay
 lda LastDrawn
 and #$3f
 ora IRPNextBits,x
 sta LastDrawn
 tya
 jmp IRPInstallPriority
IRPNextBits:
 byte $40,$80,$c0,0
IRPInitSort:
 lda #0
 sta PlanCount
 sta PlanEnd
 lda LastDrawn
 and #$c0
 sta ChosenMask
 jmp D3SortNext
 ELSE
 ; Lookup rank among exactly the live identities, not rotating empty slots.
 ldx PlanMin
 beq IRPUseBase
 IF IRP=6
 jmp IRPGeometry
IRPChooseRank:
 ENDIF
 ldy FrameClock
 lda IRPCount3,x
 IF IRP>=4
 cmp #2
 bne IRPNotTwo
 jmp IRPWeightCompare
IRPNotTwo:
 cmp #3
 bne IRPUseRank4
 ELSE
 beq IRPUseRank4
 ENDIF
 lda IRPPhase3,y
 bpl IRPUseRank
IRPUseRank4:
 lda IRPPhase4,y
IRPUseRank:
 ora PlanMin
 tax
 lda IRPRank,x
 jmp IRPInstallPriority
 ENDIF
 IF IRP>=4
IRPWeightPick:
 ldy FrameClock
 lda IRPPhase3,y
 cmp #32
 beq IRPFarRank
 cpy #57
 bcs IRPFarRank
 lda PlanActor
 bpl IRPWeightedRank
IRPFarRank:
 lda PlanActor
 eor #1
IRPWeightedRank:
 asl
 asl
 asl
 asl
 jmp IRPUseRank
 ENDIF
IRPUseBase:
 ldx FrameClock
 jsr F41MissPriority
IRPInstallPriority:
 sta Priority
 jmp D3ReservePriority
 ENDIF
 IF * > $f460
 ERR
 ENDIF
