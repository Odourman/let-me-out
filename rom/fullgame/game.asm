 IFNCONST MODE_XXIII
MODE_XXIII=0
 ENDIF
 IFNCONST B10
B10=0
 ENDIF
 IFNCONST P15
P15=0
 ENDIF
 IFNCONST SCOREFLOOR
SCOREFLOOR=0
 ENDIF
 IFNCONST AVSOUND
AVSOUND=0
 ENDIF
 IFNCONST XV
XV=0
 ENDIF
 IFNCONST BZ
BZ=0
 ENDIF
 IFNCONST IRP
IRP=0
 ENDIF
 IFNCONST F47
F47=0
 ENDIF
 IFNCONST F466
F466=0
 ENDIF
 IFNCONST F465
F465=0
 ENDIF
 IFNCONST F464
F464=0
 ENDIF
 IFNCONST F463
F463=0
 ENDIF
 IFNCONST F462
F462=0
 ENDIF
 IFNCONST F461
F461=0
 ENDIF
 IFNCONST F46
F46=0
 ENDIF
 IFNCONST F45
F45=0
 ENDIF
 IFNCONST F44
F44=0
 ENDIF
 IFNCONST F43
F43=0
 ENDIF
 IFNCONST F43_DDR
F43_DDR=0
 ENDIF
 processor 6502
 IFNCONST F_MISS
F_MISS=0
 ENDIF
 IFNCONST F_THROUGHPUT
F_THROUGHPUT=0
 ENDIF
 IFNCONST F_GATE
F_GATE=0
 ENDIF
 IFNCONST F_TAIL
F_TAIL=0
 ENDIF
 IFNCONST F_FOUR
F_FOUR=0
 ENDIF
 IFNCONST F_FAIR
F_FAIR=0
 ENDIF
 IFNCONST F_AI
F_AI=0
 ENDIF
 IFNCONST F_HORIZONTAL
F_HORIZONTAL=0
 ENDIF
 IFNCONST D3_PLANNER
D3_PLANNER=0
 ENDIF
 IFNCONST EVENT_PRIORITY
EVENT_PRIORITY=0
 ENDIF
 IFNCONST FAST_TOUCH
FAST_TOUCH=0
 ENDIF
 IFNCONST DUAL_PRIORITY
DUAL_PRIORITY=0
 ENDIF
 IFNCONST MUSIC_V4
MUSIC_V4=0
 ENDIF
 IFNCONST CURVE_AUDIO
CURVE_AUDIO=0
 ENDIF
 IFNCONST PLAYER_WALK
PLAYER_WALK=0
 ENDIF
 IFNCONST FAST_BOX
FAST_BOX=0
 ENDIF
 IFNCONST AGGRESSION
AGGRESSION=0
 ENDIF
 IFNCONST POLISH
POLISH=0
 ENDIF
 IFNCONST FINAL_OVERSCAN
FINAL_OVERSCAN=0
 ENDIF
 IFNCONST FINAL_ARCADE
FINAL_ARCADE=0
 ENDIF
 IFNCONST FINAL_GAME
FINAL_GAME=0
 ENDIF
 IFNCONST HEALTH_FAST_SPAWN
HEALTH_FAST_SPAWN=0
 ENDIF
 IFNCONST HEALTH_FAST_CARRIER
HEALTH_FAST_CARRIER=0
 ENDIF
 IFNCONST HEALTH_FAST_COLLISION
HEALTH_FAST_COLLISION=0
 ENDIF
 IFNCONST HEALTH_FAST_HMCLR
HEALTH_FAST_HMCLR=0
 ENDIF
 IFNCONST PF_SKIP_ZERO_HMOVE
PF_SKIP_ZERO_HMOVE=0
 ENDIF
 IFNCONST PF_LATE_HMOVE
PF_LATE_HMOVE=0
 ENDIF
 IFNCONST PF_PAIR_COPY
PF_PAIR_COPY=0
 ENDIF
 IFNCONST BOOT_ONLY
BOOT_ONLY=0
 ENDIF
 IFNCONST FLEX
FLEX=0
 ENDIF
 IFNCONST EVENTPLAN
EVENTPLAN=0
 ENDIF
 IFNCONST ARCADE
ARCADE=0
 ENDIF
 IFNCONST GENERAL
GENERAL=0
 ENDIF
 IFNCONST FIVE
FIVE=0
 ENDIF
 IFNCONST UNIFIED
UNIFIED=0
 ENDIF
 IFNCONST HPAIR
HPAIR=0
 ENDIF
 IFNCONST HRETRIG
HRETRIG=0
 ENDIF
 IFNCONST HKEY
HKEY=0
 ENDIF
VSYNC=$00
VBLANK=$01
WSYNC=$02
NUSIZ0=$04
NUSIZ1=$05
COLUP0=$06
REFP0=$0b
COLUP1=$07
COLUPF=$08
COLUBK=$09
CTRLPF=$0a
PF0=$0d
PF1=$0e
PF2=$0f
RESP0=$10
GRP0=$1b
GRP1=$1c
ENAM0=$1d
ENAM1=$1e
HMP0=$20
HMP1=$21
HMM0=$22
RESP1=$11
HMOVE=$2a
HMCLR=$2b
INPT4=$0c
SWCHA=$0280
SWCHB=$0282
INTIM=$0284
TIM64T=$0296

PX=$80
PY=$81
Aim=$82
Pressed=$83
Shot=$84
BX=$85
BY=$86
Direction=$87
Hunt=$88
P0Ptr=$89
BLine=$8b
TX=$8c
TY=$8d
Tmp=$8e
Tile=$8f
FrameClock=$90
 IF BLINK_ON
KeyColor=$1e
 ELSE
KeyColor=$1a
 ENDIF

NPCCount=5-F_FOUR
NX=$91
NY=$96
NDir=$9b
Life=$a0               ; 255 active, 1..8 death, zero removed
Actor=$a5
Quota=$a6
TryDir=$a7
Retry=$a8
CapStart=$a9           ; unused by the game bank
Points=$aa
PointsHi=$ab
Lives=$ac
RandomState=$ad
Carrier=$ae
KeyState=$af
KeyX=$b0
KeyY=$b1
Unlocked=$b2
RoomDone=$b3
MapPtr=$d9             ; planner scratch until the next video call
MapSavedY=$db
RoomPFBase=$dd          ; aliases logic scratch Sound after the bank-2 update
 IF ROOM_VIDEO
SplitMid=138
SplitLower=106
 ELSE
SplitMid=136
SplitLower=104
 ENDIF
RoomNumber=$ba           ; reserved slot after the five live objects and key
QueueY=$b4              ; seven entries, including sentinel
QueueX=$bb
QueueLo=$c2
XVSign=QueueLo+5 ; 4 NPC + one key maximum, sentinel has no pointer
QueueHi=$c9
QueueColor=$d0
P1Ptr=$d7
SortI=$d9
SortJ=$da
OrderEnd=$db
Omitted=$dc
Sound=$dd
Eligible=$de
Rendered=$ec
TempY=$ed
MinSetup=$ee
SetupRows=$ef
DoorColor=$ed           ; reuse TempY after Schedule
AssistRow=$8c           ; TX/TY/Tmp/Tile are dead until the logic bank
AssistX=$8d
AssistPtr=$8e
AssistColor=$a7         ; TryDir/Retry are assigned by logic before use
AssistQueue=$a8
CapPlayerFirst=AssistColor  ; the M1 path excludes both assist modes
CapPlayerNext=AssistQueue
CapWallColor=AssistPtr
AssistObject=$f5       ; pending NPC index+1 during planning, render bit afterward
BridgeOld=$f6
BridgeX=$f7
 IF FIVE
TriplePtr=QueueFirst+5
FivePtr=QueueHi+5
 ELSE
TriplePtr=BridgeOld
 ENDIF
NextQueueY=$a5           ; Actor is dead after frame planning
SplitY=$ee
SplitLow=$8e
SplitHigh=$8f
EntryX=$d9              ; SortI is dead after Schedule
AssistID=$da
QueueFirst=$e5        ; seven first-line bytes; populated while blanked
HPairSlot=$f4
HPairPtr=$ef
HPairEnd=$f1
HPairActor=$f2
HPairX=$f3
HPairY=$ed
AudioTicks=$df
Blocked=$e0     ; five retry flags, persistent across NPC update slots
 IF POLISH
Best0=QueueLo+6
Best1=QueueHi+6
Best2=QueueColor+6
 ENDIF
 IF ARCADE
ScoreBCD0=$e0
ScoreBCD1=$e1
ScoreBCD2=$e2
LifeGate=$e3
RNGHi=$e4
 ENDIF
AUDC0=$15
AUDF0=$17
AUDV0=$19
AUDC1=$16
AUDF1=$18
AUDV1=$1a
 ; Historical bridge aliases are unused by final renderer; reserve in-bank RIOT only.
AlarmTicks=BridgeOld
EffectId=BridgeX

 MAC DrawPF
 lda PFData0,y
 sta PF0
 lda PFData1,y
 sta PF1
 lda PFData2,y
 sta PF2
 ENDM
 MAC DrawSprites
 SUBROUTINE
 IF CAP_KERNEL = 0
 sta ENAM0             ; RoomFlags was zero, clear before the left-edge shot.
 ENDIF
 lda (P0Ptr),y
 sta GRP0
 IF CAP_KERNEL
 lda #0
 cpy BLine
 bne .NoShot
 lda #2
.NoShot:
 stx HMP0
 ELSE
 cpy BLine
 bne .NoShot
 lda #2
 sta ENAM0
.NoShot:
 nop                   ; preserve the no-shot GRP1 phase
 ENDIF
 lda (P1Ptr),y
 sta GRP1
 ENDM
 IF LOGIC
 ORG $f000
 include "logic.asm"
 IF R2_EVENT
 IF POLISH && BOOT_ONLY
 include "polish_menu.inc"
 ELSE
 include "predecoded_kernel.inc"
 ENDIF
 ENDIF
 IF LOGIC_MAP
 IF PROGRESSION
 include "room_pf_offsets.inc"
 IF UNIFIED
 include "unified_planner.inc"
 ENDIF
 IF F466 && LOGIC_MAP
 include "f466_pre.inc"
 ENDIF
 IF FINAL_GAME
 IF F_AI
 include "f_ai.inc"
 ELSE
 include "final_plan.inc"
 ENDIF
 ENDIF
 include "progression_collision.inc"
 IF FINAL_ARCADE
 include "final_mod_low.inc"
 IF PLAYER_WALK
 ; Bank 2 tail gap after FinalModLow, before the fixed FD00 assist planner.
AdvancePlayerGait:
 lda Aim
 clc
 adc #$10
 sta Aim
 IF F43
 lda #1
 sta NY+4 ; movement observed this frame, inactive fifth Y byte
 ENDIF
 rts
 ENDIF
 ENDIF
 IF FINAL_GAME
 include "final_plan_tail.inc"
 ENDIF
 IF FINAL_ARCADE
 IF EVENT_PRIORITY
 ; Finalize every logical update before renderer sees it. Fresh key is normalized
 ; even on death; death cancels pending door events without any earned reward.
 ORG $fe57
FinishEvents:
 lda KeyState
 cmp #3
 bne FinishDoor
 lsr KeyState
 jmp SkipUpdate
FinishDoor:
 lda RoomDone
 beq FinishPickup
 jmp CommitPending
FinishPickup:
 jmp PickupThenReturn
 IF * > $fe6d
 ERR
 ENDIF
 ENDIF
 IFCONST EMERGENCY
 IF EMERGENCY && LOGIC_MAP
 include "emergency_dual.inc"
 ELSE
 include "final_mod_high.inc"
 ENDIF
 ELSE
 include "final_mod_high.inc"
 ENDIF
 IF CURVE_AUDIO
 ORG $feed
CardinalY:
 byte 0,1,0,255,0,2,0,254,0,3,0,253,0,4,0,252
 ENDIF
 ENDIF
 IF UNIFIED
 include "unified_tables.inc"
 ENDIF
 ELSE
 include "logic_rooms.inc"
 ENDIF
 ENDIF
 include "init_forms.inc"
 IF F_AI && D3_PLANNER && BOOT_ONLY
 ORG $ff26
FPrepBridge:
 sta $fff8
 IF IRP>=3
 include "irp_phase3.inc"
 ENDIF
 ENDIF
 IF FINAL_ARCADE
 IF F_AI
 ORG $ff26
 ; Bank1 VBLANK bridge: STA $FFF8 executes there, next PC here.
 IFCONST EMERGENCY
 IF EMERGENCY && LOGIC_MAP
 jmp EmergencyPeerSetup
 ELSE
 ds 3,$ff
 ENDIF
 ELSE
 ds 3,$ff
 ENDIF
 jmp FPrep
 include "f_retry.inc"
 IF * > $ff76
 ERR
 ENDIF
 ELSE
 include "final_pos_high.inc"
 ENDIF
 ENDIF
 IF MAP_COLLISION
 ORG $ff30
MapEnter:
 sta $fff8
 ds 6,0
 rts
 ENDIF
 ELSE
 ORG $f000
VideoReset:
 sei
 cld
 ldx #$ff
 txs
 lda #0
 ldx #127
ClearRam:
 sta $80,x
 dex
 bpl ClearRam
 ldx #$2c
ClearTIA:
 sta 0,x
 dex
 bpl ClearTIA
 jmp InitBank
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
 ; Synchronize first so the expired-timer path cannot push VSYNC into another line.
 sta WSYNC
 lda #2
 sta VBLANK
 sta VSYNC
 sta WSYNC
 sta WSYNC
 sta WSYNC
 lda #0
 sta VSYNC
 IF ROOM_VIDEO
 ; Give the bank-3 planner one more line, replacing a black top row.
 sta WSYNC
 ENDIF
 ; Three former top blank rows give the six-object planner more time.
 IF ROOM_VIDEO && HPAIR
 lda #49
 ELSE
 lda #48
 ENDIF
 sta TIM64T
 IF BLINK_ON
 jmp BlinkPrepare
 ds 2,0
 ELSE
 sta WSYNC
 jsr PlanFrame
 ENDIF
PositionFrame:
 lda EntryX
 sec
 sbc #3
 ldx #0
 jsr Position
 lda Shot
 beq PositionDone
 lda BX
 sec
 sbc #2
 bcs MissileXReady
 lda #0
MissileXReady:
 ldx #2
 jsr Position
PositionDone:
 jsr FinishHorizontal
 lda #0
 sta PF0
 sta PF1
 sta PF2
 sta GRP0
 sta ENAM0
 IF ROOM_VIDEO = 0
 IF R2_EVENT
 jsr PrepareR2Event
 ELSE
 jsr SelectDoorKernel
 ENDIF
 ENDIF
BlankWait:
 lda INTIM
 bne BlankWait
 sta WSYNC
 sta VBLANK
 ldy #80
 IF ROOM_VIDEO
 IF HPAIR
 ldx #3
 ELSE
 ldx #4
 ENDIF
 ELSE
 ldx #5
 ENDIF
Top:
 sta WSYNC
 dex
 bne Top
 IF TOP_DOOR
 bit PX
 nop
 nop
 jmp BorderDoor
 ds 5,0
 ELSE
 lda #$ff
 sta PF0
 sta PF1
 sta PF2
 iny
 jmp NextRoom
 ENDIF
 IF ROOM_VIDEO
; Put the wall path within one branch of the scanline dispatcher.
WallScanline:
 ; Negative RoomFlags entries index a shared wall-transition plan.
 ; PF0 has already been initialized by FirstInteriorRow.
 stx DoorColor
 clc
 adc RoomPFBase
 tax
 lda SharedPF1,x
 sta PF1
 lda SharedPF2,x
 sta PF2
 ldx DoorColor
RoomWallSprites:
 ; Update P1 on the wall transition before selecting the missile row.
 lda (P1Ptr),y
 sta GRP1
 lda (P0Ptr),y
 sta GRP0
 lda #0
 cpy BLine
 bne WallNoShot
 lda #2
WallNoShot:
 IF CAP_KERNEL
 stx HMP0
 ELSE
 sta ENAM0
 ENDIF
 iny
 jmp NextRoom
 ENDIF
NextRoom:
 sta WSYNC
Room:
 lda RoomFlags,y
 IF ROOM_VIDEO
 beq RoomSprites
 bmi WallScanline
 IF TOP_DOOR
 cmp #4
 bcc DoorScanline
 jmp FirstInteriorRow
 ELSE
 lsr
 beq BorderDoor
 bcs SharedSpecial
 jmp FirstInteriorRow
SharedSpecial:
 jmp SpecialScanline
 ENDIF
 ELSE
 beq RoomSprites
 bmi DoorScanline
 jmp WallScanline
 ENDIF
RoomSprites:
 DrawSprites
 IF CAP_KERNEL
 cpy BLine
 bne UsualRoomTail
 nop
 nop
 nop
 nop
 lda #2
 sta ENAM1
 ENDIF
UsualRoomTail:
 jmp RoomTail
 IF CAP_KERNEL = 0
 IF ROOM_VIDEO && PF_LATE_HMOVE
 ; The CAP wall-bridge encoder is unreachable in the ordinary room kernel.
EncodeNearLeft = RejectNearLeft
 ELSE
 include "left_encode.inc"
 ENDIF
RejectNearLeftHere = RejectNearLeft
 ENDIF
 IF ROOM_VIDEO = 0 || TOP_DOOR
DoorScanline:
 lsr
 bcc BorderDoor
 jmp SpecialScanline
 ENDIF
BorderDoor:
 lda #$f0
 sta PF0
 lda #$ff
 sta PF1
 lda PFData2,y
 bit Unlocked
 beq ClosedBorder
 and #$0f
ClosedBorder:
DoorMaskWrite:
 sta PF2
 lda (P0Ptr),y
DoorPlayerWrite:
 sta GRP0
 lda #0
 sta GRP1
 sta ENAM0
 iny
 beq LastBorderLine
 jmp NextRoom
LastBorderLine:
 sta WSYNC
 jmp RoomFinishAfterSync
EncodeNearLeftShift:
 asl
 asl
 asl
 asl
 clc
 rts
RejectNearLeft:
 sec
 rts
RoomTail:
 iny
 beq RoomEnd
RoomQueueCheck:
 cpy NextQueueY
 bne NextRoom
 IF ROOM_VIDEO && PF_PAIR_COPY
 lda QueueColor,x
 and #1
 sta NUSIZ1
 ENDIF
 ; The dedicated RESP1 line holds PF/P0 until the first glyph line.
 ; AllowedSetup excludes the actual playfield transitions.
 lda QueueX,x
 beq BridgePreSync
 IF ROOM_VIDEO && PF_LATE_HMOVE
 cmp #75
 bcc NpcPreSync
 cmp #82
 bcs NpcPreSync
 jmp LateSetup
 ENDIF
NpcPreSync:
 IF ROOM_VIDEO && HPAIR
 cpx HPairSlot
 bne OrdinaryNpcSync
 jmp HPairSetup
OrdinaryNpcSync:
 ENDIF
 sta WSYNC
NpcSetupFirst:
 sec
NpcCoarse:
 sbc #15
 bcs NpcCoarse
 eor #7
 asl
 asl
 asl
 asl
 sta HMP1
 sta RESP1
NpcSetupSync:
 sta WSYNC
GlyphStart:
 IF ROOM_VIDEO && PF_SKIP_ZERO_HMOVE
 ; ASL leaves Z set iff the fine-motion register value is zero.
 beq GlyphBody
 ENDIF
 sta HMOVE
GlyphBody:
 iny
 lda (P0Ptr),y
 sta GRP0
 lda #0
 cpy BLine
 bne FirstNoShot
 lda #2
FirstNoShot:
 IF CAP_KERNEL
 sta ENAM1
 ELSE
 sta ENAM0
 ENDIF
GlyphP1:
 lda QueueFirst,x
 sta GRP1
 lda QueueColor,x
 sta COLUP1
 lda QueueLo,x
 sta P1Ptr
 lda QueueHi,x
 sta P1Ptr+1
 inx
 lda QueueY,x
 sta NextQueueY
 IF ROOM_VIDEO && PF_LATE_HMOVE
 sta HMCLR
 ENDIF
 iny
 beq RoomEnd
 jmp NextRoom
RoomEnd:
 jmp RoomFinish
BridgePreSync:
 IF R2_EVENT && CAP_KERNEL=0 && ROOM_VIDEO=0
 cpy R2Start
 bne R2OrdinaryBridge
 jmp R2EnterSwitch
R2OrdinaryBridge:
 ENDIF
 sta WSYNC
 IF CAP_KERNEL
 lda #$26
 sta COLUPF
 lda CapPlayerFirst
 sta GRP0
 nop
 ENDIF
 lda BridgeOld
 sta GRP1
 lda BridgeX
 IF CAP_KERNEL
 jmp CapPositionSF
 ELSE
 bit BridgeX
 jmp NpcSetupFirst
 IF R2_EVENT=0
 ds 7,0
 ENDIF
 ENDIF
SpecialScanline:
 lda #$26
 sta COLUPF
 lda (P1Ptr),y
 sta GRP1
 cpy AssistRow
 beq AssistStart
 lda (P0Ptr),y
 sta GRP0
 lda #0
 cpy BLine
 bne SpecialNoShot
 lda #2
SpecialNoShot:
 IF CAP_KERNEL
 stx HMP0
 ELSE
 sta ENAM0
 ENDIF
 iny                     ; generated special rows never end the room
 jmp RoomQueueCheck
AssistStart:
 cpy #156+80
 bne OrdinaryAssist
 jmp KeyAssistStart
OrdinaryAssist:
 stx AssistQueue
 lda #0
 sta GRP0
 sta GRP1
 sta ENAM0
 lda AssistX
 sta WSYNC
 sec
AssistCoarse:
 sbc #15
 bcs AssistCoarse
 eor #7
 asl
 asl
 asl
 asl
 sta HMP0
 sta RESP0
AssistSync:
 sta WSYNC
AssistMove:
 sta HMOVE
AssistInstallRegisters:
 lda AssistColor
 sta COLUP0
 lda AssistPtr
 sta P0Ptr
 lda AssistPtr+1
 sta P0Ptr+1
 lda #0
 sta HMP0
 IF ROOM_VIDEO && FIVE
 bit HPairActor
 bpl FiveNoP0Copies
 lda HPairActor
 and #7
 sta NUSIZ0
FiveNoP0Copies:
 ENDIF
 ldx AssistQueue
 iny
 iny
 iny
 jmp NextRoom
 IF ROOM_VIDEO = 0
WallScanline:
 ; The dispatcher stores PF0 shifted right so its flags stay positive.
 asl
 sta PF0
 lda PFData1,y
 sta PF1
 lda PFData2,y
 sta PF2
 ; Update P1 on the wall transition before selecting the missile row.
 lda (P1Ptr),y
 sta GRP1
 lda (P0Ptr),y
 sta GRP0
 lda #0
 cpy BLine
 bne WallNoShot
 lda #2
WallNoShot:
 IF CAP_KERNEL
 stx HMP0
 ELSE
 sta ENAM0
 ENDIF
 iny
 jmp NextRoom
 ENDIF
RoomFinish:
 sta WSYNC
RoomFinishAfterSync:
 IF ARCADE
 ; Same bottom-band length. Bank 2 dispatches the HUD, then normal update.
 lda #$ff
 jmp GameBank
 IF HEALTH_FAST_HMCLR
HealthFinishMotion:
 ; JMP 3 + LDX 2 + DEX/BNE 14 + BIT 3 + NOP 2 = 24 CPU cycles.
 ; This replaces a full blank WSYNC, preserving the visible deadline.
 ldx #3
HealthMotionWait:
 dex
 bne HealthMotionWait
 bit PX
 nop
 sta HMCLR
 rts
 ds 23,0
 ELSE
 ds 34,0
 ENDIF
 ELSE
 lda #0
 sta PF0
 sta PF1
 sta PF2
 sta GRP0
 sta ENAM0
 ldx #8
Bottom:
 sta WSYNC
 dex
 bne Bottom
 lda #2
 sta VBLANK
 lda #35
 nop
 nop
 nop
 nop
 nop
 nop
 sta TIM64T
 inc FrameClock
 jmp GameBank
 ENDIF
Overscan:
 ; INTIM changes to a one-cycle countdown after zero. Accept an early underflow.
 lda INTIM
 bmi OverscanExpired
 bne Overscan
OverscanExpired:
 jmp Frame

; A is pixel X, X is 0 for P0 and 2 for M0.
PlanFrame:
 ; Reserve the upper P0 band before scheduling the overlapping floor key.
 lda #0
 sta AssistObject
 sta CapStart
 IF ROOM_VIDEO && FIVE
 sta HPairActor
 ENDIF
 jsr PrepareKeyAssist
 jsr Schedule
 IF BLINK_ON
 lda KeyState
 and #$7f
 sta KeyState
 ELSE
 ; Preserve cycle padding without initializing the unused DoorColor scratch byte.
 jmp DoorColorReady
 ds 5,0
DoorColorReady:
 ENDIF
 sec
 lda #<(PlayerShape-80)
 sbc PY
 sta P0Ptr
 lda #>(PlayerShape-80)
 sbc #0
 sta P0Ptr+1
 lda #0
 ldx Shot
 beq NoRasterShot
 lda BY
 clc
 adc #80
NoRasterShot:
 ora CapStart
 sta BLine
 lda PX
 sta EntryX
 lda #$1e
 sta COLUP0
 lda #0
 sta AssistRow
 lda AssistObject
 beq OrdinaryAssistPlan
 jmp InstallKeyAssist
OrdinaryAssistPlan:
 lda Omitted
 beq AssistPlanDone
 jsr ScheduleAssist
AssistPlanDone:
 IF ROOM_VIDEO && FIVE
 jsr FivePlan
 ENDIF
 lda QueueY
 sta NextQueueY
 rts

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


 ; Collect non-overlapping visible slots in increasing Y each frame.
 ; Simulation X/Y are read only; omitted actors continue normal updates.
 IF ROOM_VIDEO && UNIFIED
Schedule:
 jmp $ffb0
 include "unified_triple.inc"
 ; Preserve remaining bank-3 code/graphics addresses and page timing.
 IF TOP_DOOR
 ORG $f361
 ELSE
 ORG $f35f
 ENDIF
 ELSE

Schedule:
 IF GENERAL && TOP_DOOR
 lda #10
 ELSE
 lda #2
 ENDIF
 sta OrderEnd
 lda #0
 sta SortI
 sta Omitted
 sta Eligible
 sta Rendered
 ldx #4
MeasureEligible:
 lda #255
 sta SetupRows,x
 lda Life,x
 beq NextEligible
 inc Omitted
 lda Eligible
 ora ObjectBit,x
 sta Eligible
 lda Life,x
 bpl DeathCandidate
 jsr GetShapeX
 tay
 lda LeadingBlank,y
 jmp Candidate
DeathCandidate:
 lda #1
Candidate:
 clc
 adc NY,x
 sec
 sbc #1
 jsr PreserveTile
 sta SetupRows,x
NextEligible:
 dex
 bpl MeasureEligible
 lda #255
 sta SetupRows+5
 ldy AssistObject
 beq PlanKeySlot
 sta SetupRows-1,y
PlanKeySlot:
 lda KeyState
 cmp #1
 bne PlanNext
 inc Omitted
 lda Eligible
 ora #32
 sta Eligible
 lda KeyY
 jsr PreserveTile
 sta SetupRows+5
PlanNext:
 lda #255
 sta MinSetup
 sta Actor
 ldx #5
FindNext:
 lda SetupRows,x
 cmp OrderEnd
 bcc SkipPlan
 cmp MinSetup
 bcs SkipPlan
 sta MinSetup
 stx Actor
SkipPlan:
 dex
 bpl FindNext
Planned:
 ldx SortI
 ldy Actor
 bmi EndPlan
 cpy #5
 beq LoadKeyOrigin
 lda NY,y
 jmp StoreOrigin
LoadKeyOrigin:
 lda KeyY
StoreOrigin:
 sta SortJ
 lda MinSetup
 clc
 adc #80
 sta QueueY,x
 lda Rendered
 ora ObjectBit,y
 sta Rendered
 cpy #5
 beq PlanKey
 lda NX,y
 clc
 adc #3
 sta QueueX,x
 lda #$0e
 sta QueueColor,x
 lda Life,y
 bmi LivePlan
 lda #4
 bne SetShape
LivePlan:
 jsr GetShapeY
 jmp SetShape
PlanKey:
 lda KeyX
 clc
 adc #3
 sta QueueX,x
 lda #KeyColor
 sta QueueColor,x
 lda #5
SetShape:
 tay
 sec
 lda ShapeLo,y
 sbc SortJ
 sta QueueLo,x
 sta P1Ptr
 lda ShapeHi,y
 sbc #0
 sta QueueHi,x
 sta P1Ptr+1
 sty TempY
 ldy QueueY,x
 iny
 lda (P1Ptr),y
 sta QueueFirst,x
 ldy TempY
 lda SortJ
 clc
 adc LastPlusTwo,y
 sta OrderEnd
 inc SortI
 jmp PlanNext
 ENDIF

EndPlan:
 IF ROOM_VIDEO && HPAIR
 jsr PlanHorizontalPair
 ENDIF
 IF ROOM_VIDEO && PF_PAIR_COPY
 jsr PlanNearCopy
 ENDIF
 jsr BridgeFloorKey
 IF ROOM_VIDEO = 0
 jsr PlanSmallOverlap
 ENDIF
 ldx SortI
 lda #<(PlayerShape-255)
 sta P1Ptr
 lda #>(PlayerShape-255)
 sta P1Ptr+1
 lda #0
 sta QueueY,x
 lda Omitted
 sec
 sbc SortI
 sta Omitted
 rts
PreserveTile:
 tay
 lda AllowedSetup,y
 rts
CompensateAssistX:
 sec
 lda AssistX
 sbc #45
 sta AssistX
 jmp AssistPlanDone

ShapeLo:
 byte <(Mask0-80),<(Mask1-80),<(Mask2-80),<(Mask3-80),<(DeathShape-80),<(KeyShape-80)
ShapeHi:
 byte >(Mask0-80),>(Mask1-80),>(Mask2-80),>(Mask3-80),>(DeathShape-80),>(KeyShape-80)
ObjectBit:
 byte 1,2,4,8,16,32
LeadingBlank:
 byte 0,0,2,2
LastPlusTwo:
 byte 10,10,9,9,9,7
 ds 175,0
PlayerShape:
 byte $3c,$7e,$18,$7e,$1e,$3c,$18,$24,$42
 ds 159,0             ; the upper solid tile keeps the player at Y >= 8
 IF ROOM_VIDEO = 0
 include "bridge_color.inc"
 ENDIF
 include "video.inc"
DeathShape:
 byte $00,$42,$24,$18,$a5,$18,$24,$42,$00
 ds 175,0
KeyShape:
 byte $00,$70,$50,$7e,$24,$04,$00,$00,$00
 ds 175,0
 include "schedule.inc"
 ; Search for room to reuse P0 on the other side of a quiet strip.
 ; The strip is a register-write window. The NPC still uses its RAM X/Y.
AssistNextStrip:
 dex
 bmi AssistCheckDone
 jmp AssistCheckStrip
AssistCheckDone:
 ; P1 needs the larger guard for its own setup. P0 and M0 can
 ; begin on the first line after the three-line P0 switch.
 lda SplitHigh
 sec
 sbc #3
 sta SplitHigh
 lda PY
 cmp SplitLow
 bcc AssistHumanFirst
 cmp SplitHigh
 bcc AssistReturn
 lda Shot
 beq AssistNpcFirst
 lda BY
 cmp SplitHigh
 bcc AssistReturn
AssistNpcFirst:
 lda #0
 beq AssistFind
AssistHumanFirst:
 lda Shot
 beq AssistHumanReady
 lda BY
 cmp SplitLow
 bcs AssistReturn
AssistHumanReady:
 lda #1
AssistFind:
 sta AssistID
 ldx #4
AssistCheckCandidate:
 lda Life,x
 bpl AssistNextCandidate
 lda ObjectBit,x
 bit Rendered
 bne AssistNextCandidate
 lda NY,x
 cmp SplitY
 lda AssistID
 rol
 and #1
 eor AssistID
 beq InstallAssist
AssistNextCandidate:
 dex
 bpl AssistCheckCandidate
AssistReturn:
 rts
InstallAssist:
 lda SplitY
 clc
 adc #80
 sta AssistRow
 lda ObjectBit,x
 sta AssistObject
 ora Rendered
 sta Rendered
 dec Omitted
 jsr GetShapeX
 tay
 sec
 lda ShapeLo,y
 sbc NY,x
 sta AssistPtr
 lda ShapeHi,y
 sbc #0
 sta AssistPtr+1
 lda NX,x
 ldy AssistID
 bne AssistSetSecond
 ; NPC in the upper band, then restore the player's original pointer.
 sta EntryX
 lda P0Ptr
 ldy AssistPtr
 sty P0Ptr
 sta AssistPtr
 lda P0Ptr+1
 ldy AssistPtr+1
 sty P0Ptr+1
 sta AssistPtr+1
 lda #$0e
 sta COLUP0
 lda #$1e
 ldy PX
 jmp AssistSetColor
AssistSetSecond:
 tay
 lda #$0e
AssistSetColor:
 sta AssistColor
 tya
 clc
 adc #3
 sta AssistX
 rts


 IF BLINK_ON
 include "blink.inc"
 ENDIF
 ENDIF

 IF PROGRESSION
 ORG $ff76
RoomVideoBank:
 sta $fff9
 IF LOGIC = 0
 jmp Overscan
 ELSE
 jmp RoomVideoBank
 ENDIF
 ENDIF

 IFCONST EMERGENCY
 IF EMERGENCY && LOGIC_MAP
 ; Unreachable bank-2 padding after RoomVideoBank's unconditional switch.
BZStrides:
 byte 2,2,2,3
 ENDIF
 ENDIF
 ORG $ff80
Reset:
 sta $fff6
 IF LOGIC = 0
 jmp VideoReset
 ELSE
 jmp Reset
 ENDIF
GameBank:
 IF LOGIC_BANK2
 sta $fff8
 ELSE
 sta $fff7
 ENDIF
 IF LOGIC
 jmp LogicUpdate
 ELSE
 jmp GameBank
 ENDIF
VideoBank:
 sta $fff6
 IF LOGIC = 0
 jmp Overscan
 ELSE
 jmp VideoBank
 ENDIF
InitBank:
 sta $fff7
 IF LOGIC
 jsr InitGame
 jmp StartBank
 ELSE
 ds 6,$ea
 ENDIF
StartBank:
 sta $fff6
 IF LOGIC = 0
 jmp VideoStart
 ELSE
 jmp StartBank
 ENDIF
 IF D3_PLANNER && LOGIC && BOOT_ONLY
 ; Same final-plan call/return addresses as the original bank-2 path.
 ORG $ffa1
 sta $fff7
 jmp D3Plan
D3FinalPlanReturn:
 IF F43
 lda Pressed
 cmp #1
 ELSE
 lda RoomNumber
 cmp #2
 ENDIF
 bcs D3ReturnRoomCD
 sta $fff6
 ORG $ffb1
D3ReturnRoomCD:
 sta $fff9
 ENDIF
 IF F_AI && D3_PLANNER && LOGIC && BOOT_ONLY
 ; placed before the fixed bridge area, no stack push
 ; actual origin emitted before reset in the bank1 menu tail.
 ENDIF
 IF LOGIC && BOOT_ONLY && POLISH
 ORG $ffb5
 sta $fff7
 jmp PolishMenu
 ENDIF
 IF LOGIC && BOOT_ONLY && POLISH=0
 ORG $ffb0
 sta $fff7
 jmp UnifiedSchedule
 sta $fff9
 ds 3,0
 IF FIVE
 ORG $ffc0
 sta $fff7
 jmp FivePlanBody
FiveReturn:
 sta $fff9
 ds 1,0
 ENDIF
 ENDIF
 IF LOGIC && FINAL_GAME
 ORG $ffa1
 sta $fff8
 jmp Plan
FinalPlanReturn:
 IF F43
 lda Pressed
 cmp #1
 ELSE
 lda RoomNumber
 cmp #2
 ENDIF
 bcs FinalPlanReturn3
 sta $fff6
 rts
FinalPlanReturn3:
 sta $fff9
 rts
 ENDIF
 IF LOGIC && UNIFIED
 ORG $ffa1
 sta $fff8
 jmp UnifiedPlanner
UnifiedReturn:
 sta $fff9
 rts
 ENDIF
 IF LOGIC = 0
 IF ROOM_VIDEO && HPAIR
 IF UNIFIED
CacheCapPlayer = AssistReturn
PlanHorizontalPair:
 sta $fff8
 ds 3,0
 sta $fff9
 rts
 ORG $ffb0
 sta $fff7
 ds 3,0
 sta $fff9
 jmp EndPlan
 IF FIVE
 ORG $ffc0
FivePlan:
 sta $fff7
 ds 3,0
 sta $fff9
 rts
 ENDIF
 IF FLEX
 ORG $ffca
 include "flex_delay.inc"
 ENDIF
 ELSE
 include "hpair_plan.inc"
 ENDIF
 ELSE
 IF ROOM_VIDEO && PF_PAIR_COPY
 include "pair_copy.inc"
 ELSE
 include "wall_bridge.inc"
 ENDIF
 ENDIF
 ENDIF
 IF AGGRESSION && AGGRESSION!=5 && LOGIC_MAP && FINAL_GAME
 ORG $ffb5
AggressiveStride:
 lda Hunt
 beq AggressivePatrol
 tya
 ora #8
 tay
 rts
AggressivePatrol:
 lda CapStart
 cmp #4
 bcc AggressiveStrideDone
 jmp NpcStride
AggressiveStrideDone:
 rts
 ENDIF
 IF CURVE_AUDIO && LOGIC_MAP && FINAL_GAME
 ORG $ffb5
 IF P15
 ; F461 inlines StartHuntAudio; preserve the five-byte slot.
 IF B10
B10Skip:
 rts ; keep RTS dummy fetch clear of F6 hotspots
 ds 4,0
 ELSE
P15MoveEntry:
 jmp P15MovePhase
 ds 2,0
 ENDIF
 ELSE
StartHuntAudio:
 IF MUSIC_V4
 lda #1
 sta Hunt
 rts
 ELSE
 lda Hunt
 bne AlarmStartDone
 inc Hunt
 lda #32
 sta AlarmTicks
 lda #31
 sta AUDF1
 lda #4
 sta AUDC1
 lda #1
 sta AUDV1
AlarmStartDone:
 rts
 ENDIF
 ENDIF ; P15
 IF EVENT_PRIORITY
CommitPending:
 lsr
 beq CommitExitJump
 bcc FinishPending
 lda #0
 sta RoomDone
 inc Unlocked
 lda #3
 jsr ArcadeSound
FinishPending:
 jmp SkipUpdate
CommitExitJump:
 jmp CommitExit
 ENDIF
 IF * > $ffd0
 ERR
 ENDIF
 ENDIF
 IF ARCADE && LOGIC
 ORG $ffd0
 IF BOOT_ONLY
 ds 3,0
 jmp HudStart
 ELSE
HudEnter:
 sta $fff7
 IFCONST EMERGENCY
 IF EMERGENCY && LOGIC_MAP
CorridorSwitch:
 sta $fff6
 ELSE
 ds 3,0
 ENDIF
 ELSE
 ds 3,0
 ENDIF
 ENDIF
 ENDIF
 IF CURVE_AUDIO && LOGIC_MAP && FINAL_GAME
 ORG $ffd6
AggressiveStride:
 IF B10
 ldx FrameClock
 lda Hunt
 beq B10MovePatrol
 jsr B10Hunt
 bne B10MoveReady
B10MovePatrol:
 jsr B10Patrol
 beq B10Skip
B10MoveReady:
 ; A in 1..4. Two ASLs clear C, SBC #3 therefore subtracts 4.
 ; F465MoveReady clears C before its first arithmetic.
 asl
 asl
 sbc #3
 sta Sound
 ora TryDir
 tay
 ldx Actor
 jmp F465MoveReady
 ELSE
 lda Hunt
 IF XV>=5
 IF P15
 beq P15MoveEntry
 ELSE
 beq XVPatrol
 ENDIF
 ELSE
 beq CurveDone
 ENDIF
 lda CapStart
 IF XV>=3
 cmp #2
 bcc CurveOuterJump
 cmp #5
 ELSE
 cmp #4
 bcc CurveOuterJump
 cmp #8
 ENDIF
 bcs CurveOuterJump
 lda FrameClock
 lsr
 tya
 bcc CurveDouble
 IF XV>=3
 ora #8
 ELSE
 ora #8
 ENDIF
 bne CurveSet
CurveDouble:
 IF XV>=3
 ora #4
 ELSE
 ora #4
 ENDIF
CurveSet:
 tay
CurveDone:
 rts
CurveOuterJump:
 jmp CurveOuter
 ENDIF ; B10
 ELSE
 IF AGGRESSION=5 && LOGIC_MAP && FINAL_GAME
 ORG $ffd6
AggressiveStride:
 lda Hunt
 beq AggressivePatrol
 lda FrameClock
 lsr
 tya
 bcc AggressiveDouble
 ora #8
 bne AggressiveSet
AggressiveDouble:
 ora #4
AggressiveSet:
 tay
 rts
AggressivePatrol:
 lda CapStart
 cmp #4
 bcc AggressiveStrideDone
 jmp NpcStride
AggressiveStrideDone:
 rts
 ENDIF
 ENDIF
 IF AVSOUND & 1 && BOOT_ONLY && D3_PLANNER
 ORG $ffd6
AVCheckShot:
 lda AudioTicks
 and #$f0
 beq AVNormalShot
 cmp #$10
 bne AVReturnShot
 ; Destroy remains on channel 0; bass is displaced for one update.
 lda #12
 sta AUDC1
 lda #14
 sta AUDF1
 lda #5
 sta AUDV1
AVReturnShot:
 jmp MusicReturn
AVNormalShot:
 jmp MusicShot
 ENDIF
 IF * > $fff6
 ERR
 ENDIF
 ORG $fffa
 word Reset,Reset,Reset
