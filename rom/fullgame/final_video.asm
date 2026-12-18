 IFNCONST F462
F462=0
 ENDIF
 IFNCONST F46
F46=0
 ENDIF
 IFNCONST F45
F45=0
 ENDIF
 IFNCONST F43
F43=0
 ENDIF
 IFNCONST F43_DDR
F43_DDR=0
 ENDIF
 IFNCONST F_YELLOW
F_YELLOW=0
 ENDIF
 IFNCONST F_TAIL
F_TAIL=0
 ENDIF
 IFNCONST F_EDGE
F_EDGE=0
 ENDIF
 processor 6502
 IFNCONST D3_PLANNER
D3_PLANNER=0
 ENDIF
 IFNCONST PLAYER_WALK
PLAYER_WALK=0
 ENDIF
 IFNCONST POLISH
POLISH=0
 ENDIF
 IFNCONST MODE_XXIII
MODE_XXIII=0
 ENDIF
 IFNCONST FINAL_ARCADE
FINAL_ARCADE=0
 ENDIF
 IFNCONST FINAL_LATE
FINAL_LATE=0
 ENDIF
; A simpler one-line renderer. P0 and M0 are owned by the player. P1 is
; allocated to complete vertical bands with temporal fairness when necessary.
; All logical actors remain active. No change to sprite masks or collisions.
 include "final_ram.inc"
 include "final_alias.inc"
 ORG $f000
VideoReset:
 sei
 cld
 ldx #$ff
 txs
 lda #0
 ldx #127
ClearRAM:
 sta $80,x
 dex
 bpl ClearRAM
 ldx #$2c
ClearTIA:
 sta 0,x
 dex
 bpl ClearTIA
 IF FINAL_ARCADE
 IF MODE_XXIII
 lda #$e0 ; Classic; suppress SELECT/FIRE carry-through until released.
 ELSE
 lda #$80
 ENDIF
 sta CapStart
 ENDIF
 IF F43_DDR
 jmp F43ColdInit
 ELSE
 jmp InitBank
 ENDIF
VideoStart:
 lda #1
 sta CTRLPF
 lda #$1e
 sta COLUP0
 lda #$0e
 sta COLUP1
 lda #$26
 sta COLUPF
Frame:
 sta WSYNC
 lda #2
 sta VBLANK
 sta VSYNC
 sta WSYNC
 sta WSYNC
 sta WSYNC
 lda #0
 sta VSYNC
 IF POLISH
 lda #50
 ELSE
 IF FINAL_ARCADE
 lda #51
 ELSE
 lda #52
 ENDIF
 ENDIF
 sta TIM64T
 lda FrameClock
 cmp #60
 bcc ClockOK
 lda #0
 sta FrameClock
ClockOK:
 IF POLISH
 lda CapStart
 bmi PolishMenuSwitch
 IF F45
 jmp F45VideoGate
 nop ; retain visible-kernel addresses
 ELSE
 lda Lives
 bne PolishPlay
 ENDIF
PolishMenuSwitch:
 jmp $ffb5
PolishPlay:
 ENDIF
 lda #0
 sta NUSIZ0
 sta NUSIZ1
 sta GRP0
 sta GRP1
 sta ENAM0
 sta ENAM1
 sta HMCLR
 lda #$1e
 sta COLUP0
 lda #$26
 sta COLUPF
 lda #1
 sta CTRLPF
 jsr FinalPlanCall
 lda #255
 sta BLine
 lda Shot
 beq NoShotPosition
 lda BY
 sta BLine
 lda BX
 sec
 sbc #2
 bcs ShotXOK
 lda #0
ShotXOK:
 ldx #2
 jsr Position
NoShotPosition:
 lda P0InitialColor
 IF PLAYER_WALK
 sta REFP0
 ora #8
 ENDIF
 sta COLUP0
 lda P0InitialX
 sec
 sbc #3
 bcs PlayerXOK
 lda #0
PlayerXOK:
 ldx #0
 jsr Position
 lda #<BlankMask
 sta P1Ptr
 lda #>BlankMask
 sta P1Ptr+1
 lda PlanCount
 beq NoFirst
 lda QueueLo
 sta P1Ptr
 lda QueueHi
 sta P1Ptr+1
 lda QueueColor
 sta COLUP1
 lda QueueX
 sec
 sbc #3
 bcs FirstXOK
 lda #0
FirstXOK:
 ldx #1
 jsr Position
NoFirst:
 sta WSYNC
 sta HMOVE
 sta WSYNC
 sta HMCLR
 IF FINAL_LATE
 lda #$80
 sta HMP0
 sta HMM0
 ENDIF
 lda #1
 sta NextSlot
 jsr PrepareEvent
 ldx RoomNumber
 txa
 and #1
 tax
 IF POLISH
 IF F43
 ldx RoomNumber
 lda RoomPFStarts,x
 ELSE
 lda #1
 cpx #0
 beq TileIndexReady
 lda #23
TileIndexReady:
 ENDIF
 sta RoomPFBase
 ELSE
 lda PF1Lo,x
 sta PF1Ptr
 lda PF1Hi,x
 sta PF1Ptr+1
 lda PF2Lo,x
 sta PF2Ptr
 lda PF2Hi,x
 sta PF2Ptr+1
 ENDIF
 lda #$ff
 ldx Unlocked
 beq DoorMaskReady
 lda #$0f
DoorMaskReady:
 sta DoorMask
 lda #0
 sta PF0
 sta PF1
 sta PF2
 sta GRP0
 sta GRP1
 sta ENAM0
WaitBlank:
 lda INTIM
 bne WaitBlank
 sta WSYNC
 sta VBLANK
 IF FINAL_ARCADE && POLISH=0
 lda CapStart
 bmi ShowMenu
 lda Lives
 bne MenuDoneCheck
ShowMenu:
 jmp MenuKernel
MenuDoneCheck:
 ENDIF
 ldy #0
 IF POLISH
 lda RoomNumber
 and #1
 tax
 ENDIF
 ; eight top border scanlines, followed by 160 interior and eight bottom.
TopBorder:
 sta WSYNC
 lda #$f0
 sta PF0
 lda #$ff
 sta PF1
 IF POLISH
 cpx #0
 bne TopSolid
 lda DoorRows,y
 and DoorMask
 jmp TopPFReady
TopSolid:
 lda #$ff
TopPFReady:
 ELSE
 IF TOP_DOOR
 lda DoorRows,y
 and DoorMask
 ELSE
 lda #$ff
 ENDIF
 ENDIF
 sta PF2
 lda (P0Ptr),y
 sta GRP0
 iny
 cpy #8
 bne TopBorder
 ; First interior line changes PF0. The leftmost PF1 bit is zero.
 IF POLISH
 ldx RoomPFBase
 lda PF2Compact,x
 sta P0Setup
 lda PF1Compact,x
 tax
 ELSE
 lda (PF1Ptr),y
 tax
 ENDIF
 lda #0
 cpy BLine
 bne FirstLineSync
 lda #2
FirstLineSync:
 sta WSYNC
 sta ENAM0
 lda #$10
 sta PF0
 stx PF1
 lda (P0Ptr),y
 sta GRP0
 lda (P1Ptr),y
 sta GRP1
 IF POLISH
 lda P0Setup
 ELSE
 lda (PF2Ptr),y
 ENDIF
 sta PF2
 iny
 jmp NextInterior

PrepareLine:
 IF POLISH
 tya
 and #7
 bne PlainLine
 inc RoomPFBase
 ldx RoomPFBase
 lda PF1Compact,x
 sta P0Setup
 lda PF2Compact,x
 tax
 ELSE
 lda (PF1Ptr),y
 tax
 ENDIF
 lda #0
 cpy BLine
 bne SyncLine
 lda #2
SyncLine:
 sta WSYNC
 sta ENAM0
 lda (P0Ptr),y
 sta GRP0
 lda (P1Ptr),y
 sta GRP1
 IF POLISH
 lda P0Setup
 sta PF1
 stx PF2
 ELSE
 stx PF1
 lda (PF2Ptr),y
 sta PF2
 ENDIF
 iny
 IF POLISH
 jmp NextInterior
PlainLine:
 lda #0
 cpy BLine
 bne PlainSync
 lda #2
PlainSync:
 sta WSYNC
 sta ENAM0
 lda (P0Ptr),y
 sta GRP0
 lda (P1Ptr),y
 sta GRP1
 iny
 ENDIF
NextInterior:
 cpy #168
 IF POLISH
 bne InteriorNotBottom
 lda RoomNumber
 and #1
 tax
 jmp BottomBorder
InteriorNotBottom:
 ELSE
 beq BottomBorder
 ENDIF
 cpy NextSetup
 beq SetupPre
 jmp PrepareLine

; The setup and motion scanlines are selected away from all tile transitions.
; The previous PF values remain valid. P0 and M0 continue drawing.
SetupPre:
 bit NextType
 bpl SetupPre1
 jmp SetupPre0
SetupPre1:
 lda (P0Ptr),y
 sta P0Setup
 lda #0
 cpy BLine
 bne SetupSync
 lda #2
SetupSync:
 IF FINAL_LATE
 iny
 ENDIF
 sta WSYNC
 sta ENAM0               ; c3
 lda P0Setup
 sta GRP0                ; c9
 lda #0
 sta GRP1                ; c14
 jmp (DelayPtr)          ; c19, timed delay paths reach RESP1 at c22+5q
 IF FINAL_LATE=0
ResetP1:
 sta RESP1
 iny
 sta WSYNC
 ENDIF
MotionRow:
 IF FINAL_LATE=0
 sta HMOVE
 ENDIF
 lda #0
 cpy BLine
 bne MotionNoShot
 lda #2
MotionNoShot:
 sta ENAM0
 lda (P0Ptr),y
 sta GRP0
 ldx NextSlot
 lda QueueLo,x
 sta P1Ptr
 lda QueueHi,x
 sta P1Ptr+1
 lda QueueColor,x
 sta COLUP1
 inx
 stx NextSlot
 lda QueueY,x
 sta NextSetup
 iny
 lda #0
 cpy BLine
 bne PrimeSync
 lda #2
PrimeSync:
 sta WSYNC
 sta ENAM0
 lda (P0Ptr),y
 sta GRP0
 lda (P1Ptr),y
 sta GRP1
 ; Third nontransition line updates the following event's positioning data.
 IF F_TAIL
 ; X already is NextSlot from MotionRow. P0 can be the last event.
 lda QueueColor,x
 bmi TailPrime0
 ENDIF
 IF F_TAIL=0
 ldx NextSlot
 ENDIF
 lda FineQueue,x
 sta HMP1
 lda DelayQueue,x
 tax
 lda DelayLo,x
 sta DelayPtr
 lda DelayHi,x
 sta DelayPtr+1
 iny
 IF F_TAIL
 ; Prime row is setup+2, setup residue 1..4. Next row is 4..7, never a PF transition.
 jmp PlainLine
TailPrime0:
 sta NextType
 lda FineQueue,x
 sta HMP0
 lda #$80
 sta HMP1
 lda DelayQueue,x
 tax
 lda Delay0Lo,x
 sta DelayPtr
 lda Delay0Hi,x
 sta DelayPtr+1
 iny
 ; Multi-tail plan has no shot, and this next row is nontransition.
 lda #0
 jmp PlainSync
 ELSE
 jmp PrepareLine
 ENDIF

BottomBorder:
 IF F46
 IF F462
 ; X is dead after the last interior row; preserve Y and fetch P0 before
 ; WSYNC. Use RoomNumber parity rather than retaining the door side in X.
 ; New schedule PF2 c3, GRP0 c6, GRP1 c11, ENAM0 c14, PF0 c19, PF1 c24.
 ; One NOP preserves every downstream video/mask address.
 lda (P0Ptr),y
 tax
 lda RoomNumber
 lsr
 lda #$ff
 bcc F46BottomReady
 lda DoorRows-168,y
 and DoorMask
F46BottomReady:
 sta WSYNC
 sta PF2
 stx GRP0
 lda #0
 sta GRP1
 sta ENAM0
 lda #$f0
 sta PF0
 lda #$ff
 sta PF1
 nop
 ELSE
 ; Prepare the next PF2 byte BEFORE WSYNC. The prior kernel wrote PF2
 ; after its x48 latch, causing missing/jumping first low-nibble pixels.
 cpx #0
 beq F46BottomSolid
 lda DoorRows-168,y
 and DoorMask
 jmp F46BottomReady
F46BottomSolid:
 lda #$ff
F46BottomReady:
 sta WSYNC
 sta PF2
 lda #0
 sta GRP1
 sta ENAM0
 lda #$f0
 sta PF0
 lda #$ff
 sta PF1
 lda (P0Ptr),y
 sta GRP0
 ENDIF
 ELSE
 sta WSYNC
 IF F_EDGE
 lda #0
 sta GRP1
 IF F_YELLOW
 sta ENAM0 ; turn off prior scanline's projectile before visible edge
 ENDIF
 ENDIF
 IF F46
 ; PF0/PF1 must be latched before their left-half beam positions.
 ; P0 can reach the bottom border only through X64..88 aperture.
 lda #$f0
 sta PF0
 lda #$ff
 sta PF1
 lda (P0Ptr),y
 sta GRP0
 ELSE
 lda (P0Ptr),y
 sta GRP0
 lda #$f0
 sta PF0
 lda #$ff
 sta PF1
 ENDIF
 IF POLISH
 cpx #0
 beq BottomSolid
 lda DoorRows-168,y
 and DoorMask
 jmp BottomPFReady
BottomSolid:
 lda #$ff
BottomPFReady:
 ELSE
 IF TOP_DOOR
 lda #$ff
 ELSE
 lda DoorRows-168,y
 and DoorMask
 ENDIF
 ENDIF
 sta PF2
 ENDIF
 IF F_YELLOW=0
 lda #0
 IF F_EDGE=0
 sta GRP1
 ENDIF
 sta ENAM0
 ENDIF
 iny
 cpy #176
 bne BottomBorder
 sta WSYNC
 lda #$ff
 jmp GameBank

Overscan:
 lda INTIM
 bmi OverscanExpired
 bne Overscan
OverscanExpired:
 jmp Frame

Position:
 sta WSYNC
 sec
PositionCoarse:
 sbc #15
 bcs PositionCoarse
 eor #7
 asl
 asl
 asl
 asl
 sta HMP0,x
 sta RESP0,x
 rts

SetupPre0:
 lda (P1Ptr),y
 sta P0Setup
 lda #0
 cpy BLine
 bne SetupSync0
 lda #2
SetupSync0:
 iny
 sta WSYNC
 sta ENAM0
 lda P0Setup
 sta GRP1
 lda #0
 sta GRP0
 jmp (DelayPtr)
MotionRow0:
 lda #0
 cpy BLine
 bne MotionNoShot0
 lda #2
MotionNoShot0:
 sta ENAM0
 lda (P1Ptr),y
 sta GRP1
 ldx NextSlot
 lda QueueLo,x
 sta P0Ptr
 lda QueueHi,x
 sta P0Ptr+1
 lda QueueColor,x
 IF PLAYER_WALK
 sta REFP0
 ENDIF
 and #$7f
 IF PLAYER_WALK
 ora #8
 ENDIF
 sta COLUP0
 iny
 jmp PrepareLine

PrepareEvent:
 ldx NextSlot
 lda QueueY,x
 sta NextSetup
 lda QueueColor,x
 sta NextType
 bmi PrepareEvent0
 lda FineQueue,x
 sta HMP1
 lda DelayQueue,x
 tax
 lda DelayLo,x
 sta DelayPtr
 lda DelayHi,x
 sta DelayPtr+1
 rts
PrepareEvent0:
 lda FineQueue,x
 sta HMP0
 lda #$80
 sta HMP1
 lda DelayQueue,x
 tax
 lda Delay0Lo,x
 sta DelayPtr
 lda Delay0Hi,x
 sta DelayPtr+1
 rts

 include "final_data.inc"
 IF F43_DDR
F43ColdInit:
 lda #0
 sta $0281
 sta $0283
 jmp InitBank
 ENDIF
 IF FINAL_ARCADE && POLISH=0
 include "final_menu.inc"
 ENDIF
 IF F45
F45VideoGate:
 lda Lives
 bne F45VideoPlay
 lda RoomDone
 cmp #3
 bcs F45VideoPlay
 jmp PolishMenuSwitch
F45VideoPlay:
 jmp PolishPlay
 ENDIF
 IF * > $ff76
 ERR
 ENDIF
 IFCONST EMERGENCY
 IF EMERGENCY
 include "emergency_corridor.inc"
 ENDIF
 ENDIF
 ORG $ff76
RoomVideoBank:
 sta $fff9
 jmp Overscan
 ORG $ff80
Reset:
 sta $fff6
 jmp VideoReset
GameBank:
 sta $fff8
 jmp GameBank
VideoBank:
 sta $fff6
 jmp Overscan
InitBank:
 sta $fff7
 ds 6,$ea
StartBank:
 sta $fff6
 jmp VideoStart
 ORG $ffa1
FinalPlanCall:
 IF D3_PLANNER
 sta $fff7
 ELSE
 sta $fff8
 ENDIF
 IFCONST EMERGENCY
 IF EMERGENCY
 ORG $ffa4
CorridorRejectReturn:
 sta $fff8 ; next PC $ffa7 = FinalPlanReturn
CorridorDone:
 ldx Quota
 ldy TY
 jmp CorridorReturn
 ENDIF
 ENDIF
 ORG $ffb0
 rts
 IFCONST EMERGENCY
 IF EMERGENCY
 ORG $ffb1
CorridorRejectJump:
 jmp CorridorRejectReturn
 ENDIF
 ENDIF
 ORG $ffb4
 rts
 IF POLISH
 ORG $ffb5
 sta $fff7
 ENDIF
 IFCONST EMERGENCY
 IF EMERGENCY
 ORG $ffb8
CorridorBlock1Start:
 byte 33,65,41,33,57,65,41,65
CorridorBlock1End:
 byte 73,89,57,81,73,81,81,81
CorridorBlock2Start:
 byte 113,97,129,105,113,105,105,105
 ORG $ffd6
 ; Bank2 already folded and selected the exact partial class; Y=class,
 ; TY=direction. No repeated classification or bank2 full-column detour.
 jmp CorridorClass
CorridorBlock2End:
 byte 153,121,145,153,129,121,145,121
CorridorOuter:
 byte 25,37,13,37
CorridorMiddle:
 byte 36,48,45,52
CorridorCenter:
 byte 56,77,60,72
CorridorLastBand:
 txa
 cmp CorridorBlock2End,y
 bcc CorridorRejectJump
 jmp CorridorDone
 ENDIF
 ENDIF
 ORG $fffa
 word Reset,Reset,Reset
