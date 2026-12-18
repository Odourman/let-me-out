InitGame:
 lda #3
 sta Lives
 lda INTIM
 eor #$6d
 bne InitialSeed
 lda #$6d
InitialSeed:
 sta RandomState
 IF ARCADE
 eor #$a7
 sta RNGHi
 ENDIF
 jsr InitRoom
 jmp InitForms
InitRoom:
 lda #0
 sta Hunt
 IF CURVE_AUDIO
 sta AlarmTicks
 sta AUDV1
 ENDIF
 sta Shot
 sta Pressed
 sta RoomDone
 sta KeyState
 sta Unlocked
 sta Quota
 IF F_FOUR
 ; Fifth physical storage slot is permanently inactive, not an actor.
 sta Life+4
 sta NX+4
 sta NY+4
 sta NDir+4
 ENDIF
 lda #12
 sta PX
 lda #82
 sta PY
 lda #8
 sta Aim
 IF ARCADE
SpawnDraw:
 jsr Random
 cmp #252
 bcs SpawnDraw
 ELSE
 jsr Random
 ENDIF
 IF FINAL_ARCADE
 jsr FinalSpawnModulo
 ELSE
 IF HEALTH_FAST_SPAWN && ARCADE && LOGIC_MAP
 jsr HealthSpawnModulo
 nop
 nop
 nop
 nop
 nop
 ELSE
 sec
SpawnModulo:
 sbc #7
 bcs SpawnModulo
 adc #7
 tay
 ENDIF
 ENDIF
 ldx #0
 IF PROGRESSION && LOGIC_MAP
 lda RoomNumber
 bne InitLaterSpawns
 ENDIF
SpawnLoop:
 lda SpawnX,y
 sta NX,x
 lda SpawnY,y
 sta NY,x
 lda NDir,x
 and #$0c
 ora SpawnDir,y
 sta NDir,x
 lda #0
 IF ARCADE=0
 sta Blocked,x
 ENDIF
 lda #255
 sta Life,x
 iny
 cpy #7
 bcc SpawnNext
 ldy #0
SpawnNext:
 inx
 cpx #NPCCount
 bcc SpawnLoop
ChooseCarrier:
 IF F_FOUR
 ; Accept states 1..FC00 inclusive: exactly 63*1024 nonzero states.
 ; Four forms occupy low byte; carrier = high byte &3, independent.
 jsr Random
 lda RNGHi
 cmp #$fc
 bcc FourCarrierValid
 bne ChooseCarrier
 lda RandomState
 bne ChooseCarrier
FourCarrierValid:
 lda RNGHi
 and #3
 sta Carrier
 IF F47 && LOGIC_MAP
 jmp F47InitPreview
 ELSE
 rts
 ENDIF
 ELSE
 jsr Random
 IF ARCADE
 ; Accept the 61440-state domain, exactly 12 * 4^5 * 5.
 ; Lower ten bits identify five forms, full state mod5 identifies
 ; the carrier. CRT makes every joint combination equally frequent
 ; in one complete accepted-state cycle. Reject the remaining states.
 lda RNGHi
 cmp #$f0
 bcc CarrierDrawValid
 bne ChooseCarrier
 lda RandomState
 bne ChooseCarrier
CarrierDrawValid:
 lda RandomState
 clc
 adc RNGHi
 adc #0
 ENDIF
 IF FINAL_ARCADE
 jsr FinalCarrierModulo
 sta Carrier
 rts
 ELSE
 IF HEALTH_FAST_CARRIER && ARCADE && LOGIC_MAP
HealthCarrierModulo:
 cmp #160
 bcc HealthMod80
 sbc #160
HealthMod80:
 cmp #80
 bcc HealthMod40
 sbc #80
HealthMod40:
 cmp #40
 bcc HealthMod20
 sbc #40
HealthMod20:
 cmp #20
 bcc HealthMod10
 sbc #20
HealthMod10:
 cmp #10
 bcc HealthMod5
 sbc #10
HealthMod5:
 cmp #5
 bcc HealthModDone
 sbc #5
HealthModDone:
 sta Carrier
 rts
 ELSE
 sec
CarrierModulo:
 sbc #5
 bcs CarrierModulo
 adc #5
 sta Carrier
 rts
 ENDIF
 ENDIF

 ENDIF ; F_FOUR
 IF PROGRESSION && LOGIC_MAP
InitLaterSpawns:
 lda LaterSpawnX,y
 sta NX,x
 lda LaterSpawnY,y
 sta NY,x
 lda NDir,x
 and #$0c
 ora SpawnDir,y
 sta NDir,x
 lda #0
 IF ARCADE=0
 sta Blocked,x
 ENDIF
 lda #255
 sta Life,x
 iny
 cpy #7
 bcc LaterSpawnNext
 ldy #0
LaterSpawnNext:
 inx
 cpx #NPCCount
 bcc InitLaterSpawns
 jmp ChooseCarrier
 ENDIF

Random:
 IF ARCADE
 lsr RNGHi
 ror RandomState
 bcc NoRandomTap
 lda RNGHi
 eor #$b4
 sta RNGHi
NoRandomTap:
 lda RandomState
 rts
 ELSE
 lda RandomState
 lsr
 bcc NoRandomTap
 eor #$b8
NoRandomTap:
 sta RandomState
 rts
 ENDIF

 IF BOOT_ONLY
; Bank 1: InitBank enters InitGame and runtime GameBank switches
; target bank 2. Keep init and R2 predecoded kernel at original addresses.
LogicUpdate = $f07c
 IF ARCADE
 include "arcade_hud_setup.inc"
 IF F_FAIR
 include "f_count.inc"
 ENDIF
 ENDIF
 IF D3_PLANNER
 include "d3_measure.inc"
 ENDIF
 IF POLISH
 include "arcade_hud_rows012.inc"
 IF D3_PLANNER
 include "d3_position_data.inc"
 IF IRP
 include "irp_dispatch.inc"
 ENDIF
 ENDIF
 IF F_FAIR
 include "f_fair_phase.inc"
 ENDIF
 include "arcade_hud_lives.inc"
 IF IRP
 include "irp_select.inc"
 ENDIF
 IF F_FAIR
 include "f_fair.inc"
 ENDIF
 include "arcade_hud_rows34.inc"
 IF D3_PLANNER
 include "d3_sort.inc"
 IF F_HORIZONTAL
 include "f_pair.inc"
 ENDIF
 ENDIF
 ELSE
 include "unified_schedule.inc"
 ENDIF
 ORG BOOT_SPAWN_ORG
 include "boot_spawns.inc"
 IF D3_PLANNER
 include "d3_finish.inc"
 IF IRP>=4
 include "irp_near.inc"
 ENDIF
 IF F_FAIR
 include "f_select_0_3.inc"
 ENDIF
 ENDIF
 ELSE
LogicUpdate:
 IF ARCADE
 cmp #$ff
 bne ArcadeUpdate
 jmp HudEnter
ArcadeUpdate:
 ENDIF
 IF F43_DDR && F_AI
 jsr InputPortsAndRandom
 ELSE
 jsr Random
 ENDIF
 lda SWCHB
 lsr
 bcs NotReset
 IF MODE_XXIII
 jmp ModeResetTitle
 ENDIF
ResetGame:
 lda #0
 sta Points
 sta PointsHi
 IF ARCADE
 sta ScoreBCD0
 sta ScoreBCD1
 sta ScoreBCD2
 sta LifeGate
 sta AudioTicks
 sta AUDV0
 ENDIF
 IF PROGRESSION && LOGIC_MAP
 IF MODE_XXIII
 ELSE
 sta RoomNumber
 ENDIF
 IF FINAL_ARCADE
 IF MODE_XXIII=0
 sta CapStart
 ENDIF
 jsr Random
 and #3
 sta RoomNumber
 ENDIF
 ENDIF
 lda #3
 sta Lives
 jsr InitRoom
 jsr InitForms
 IF FINAL_ARCADE
 lda #1
 sta Pressed
 jmp SkipUpdate
 ELSE
 jmp VideoBank
 ENDIF
NotReset:
 IF ARCADE
 jsr ArcadeAudioTick
 ENDIF
 IF FINAL_ARCADE
 IF F45
 jmp F45Dispatch
F45CheckLives:
 ELSE
 lda CapStart
 bmi MenuDispatch
 ENDIF
 lda Lives
 bne FinalActive
MenuDispatch:
 jmp FinalMenuInput
FinalActive:
 ELSE
 lda Lives
 beq SkipUpdate
 ENDIF
 lda RoomDone
 IF PROGRESSION && LOGIC_MAP
 beq ActiveRoom
 IF FINAL_ARCADE
 jsr FinalNextRoom
 ELSE
 lda RoomNumber
 cmp #3
 bcs SkipUpdate
 inc RoomNumber
 ENDIF
 jsr InitRoom
 jsr InitForms
 jmp SkipUpdate
ActiveRoom:
 lda RoomNumber
 clc
 adc #>CollisionA_OPEN_01
 sta MapPtr+1
 lda #0
 sta MapPtr
 ELSE
 bne SkipUpdate
 ENDIF
 IF ARCADE=0
 lda AudioTicks
 beq VolumeReady
 dec AudioTicks
 bne VolumeReady
 lda #0
 sta AUDV0
VolumeReady:
 ENDIF
 jsr DeathTicks
 jsr Gameplay
 IF EVENT_PRIORITY
 ; Pending exit retains original no-NPC-move crossing, but shot/contact resolve.
 lda RoomDone
 cmp #1
 beq CheckContact
 jsr MoveNPC
CheckContact:
 jsr Touch
 jmp FinishEvents
PickupThenReturn:
 jsr KeyPickup
 ELSE
 lda RoomDone
 bne SkipUpdate
 jsr KeyPickup
 jsr MoveNPC
 jsr Touch
 ENDIF
SkipUpdate:
 IF PROGRESSION && LOGIC_MAP
 ldx RoomNumber
 IF FINAL_GAME
 cpx #2
 bcc ReturnRoomA
 ELSE
 beq ReturnRoomA
 ENDIF
 lda RoomPFOffset,x
 sta RoomPFBase
 jmp RoomVideoBank
ReturnRoomA:
 ENDIF
 jmp VideoBank

Gameplay:
 IF F462
 lda #0
 sta MapSavedY ; per-update shot envelope/cache invalid
 ENDIF
 ; Convert active-low direction to R L D U bits.
 lda SWCHA
 eor #$ff
 lsr
 lsr
 lsr
 lsr
 tax
 IF F46
 cpx #12 ; left+right conflict, even with an otherwise valid vertical axis
 bcs Released
 ENDIF
 lda Dx,x
 ora Dy,x
 IF F46
 bne F46ValidAim
 jmp Released ; neutral or contradictory: no new shot, keep old shot alive
F46ValidAim:
 ELSE
 beq KeepAim
 ENDIF
 IF PLAYER_WALK
 ; Aim low nibble remains the original direction; high nibble stores
 ; movement distance, without allocating a new RIOT byte.
 txa
 eor Aim
 and #$0f
 eor Aim
 sta Aim
 ELSE
 stx Aim
 ENDIF
KeepAim:
 lda INPT4
 bmi Released
 IF PLAYER_WALK
 IF F43
 lda #1
 sta Pressed
 lda Shot
 beq FireNewShot
 jmp StepShot
 ELSE
 lda Pressed
 bne FireAlreadyActive
 inc Pressed
 lda Shot
 beq FireNewShot
FireAlreadyActive:
 jmp StepShot
 ENDIF
FireNewShot:
 ELSE
 lda Pressed
 bne StepShot
 inc Pressed
 lda Shot
 bne StepShot
 ENDIF
 inc Shot
 IF CURVE_AUDIO
 IF F461
 lda #1
 sta Hunt ; V4 StartHuntAudio is exactly this plus RTS
 ELSE
 jsr StartHuntAudio
 ENDIF
 ELSE
 lda #1
 sta Hunt
 ENDIF
 lda Aim
 IF PLAYER_WALK
 and #$0f
 ENDIF
 sta Direction
 IF F43
 tax
 ENDIF
 lda PX
 clc
 IF F43
 adc FireX,x
 ELSE
 adc #3
 ENDIF
 sta BX
 lda PY
 clc
 IF F43
 adc FireY,x
 ELSE
 adc #4
 ENDIF
 sta BY
 IF ARCADE
 IF F461
 jsr F461ShotSound
 ELSE
 lda #0
 jsr ArcadeSound
 ENDIF
 ENDIF
 IF F44=2
 ; Check the actual muzzle point before advancing. Same wall-first rule.
 IF F465
 jsr F462PointFull
 ELSE
 jsr F44CheckPoint
 ENDIF
 ENDIF
 jmp StepShot
Released:
 lda #0
 sta Pressed
 IF F43
 sta NY+4
 ENDIF
 stx Tmp
 lda Dx,x
 beq MoveY
NormalX:
 clc
 adc PX
 sta TX
 lda PY
 sta TY
 IF F465 && F466=0
 ; Border rows can be special door-passage states; keep full predicate there.
 cmp #8
 bcc F465PlayerXFull
 cmp #160
 bcs F465PlayerXFull
 lda PX
 and #3
 bne F465PlayerXClear
F465PlayerXFull:
 ENDIF
 jsr HitBox
 bcs MoveY
F465PlayerXClear:
 lda TX
 sta PX
 IF PLAYER_WALK
 jsr AdvancePlayerGait
 ENDIF
MoveY:
 ldx Tmp
 lda Dy,x
 beq StepShot
 IF POLISH
 bmi PolishMoveUp
 lda RoomNumber
 and #1
 beq PolishOrdinaryY
 bne PolishDoorY
PolishMoveUp:
 lda RoomNumber
 and #1
 bne PolishOrdinaryY
PolishDoorY:
 ELSE
 IF TOP_DOOR
 bpl MoveOrdinaryY
 ELSE
 bmi MoveOrdinaryY
 ENDIF
 ENDIF
 jsr VerticalDoor
 IF EVENT_PRIORITY
 bcs StepShot
 ELSE
 bcs DoneGameplay
 ENDIF
 IF POLISH
PolishOrdinaryY:
 ENDIF
 ldx Tmp
 lda Dy,x
MoveOrdinaryY:
 clc
 adc PY
 sta TY
 lda PX
 sta TX
 IF F461
 ; After an accepted X update, the current 8x9 box was checked at
 ; this X. If the new Y stays in its eight-pixel tile row, both
 ; sampled rows and all horizontal mask bits are identical.
 IF F465 && F466=0
 lda PY
 cmp #8
 bcc F461YCheck
 cmp #160
 bcs F461YCheck
 ELSE
 lda NY+4
 beq F461YCheck
 ENDIF
 lda TY
 eor PY
 cmp #8
 bcc F461YAccepted
F461YCheck:
 ENDIF
 jsr HitBox
 bcs StepShot
F461YAccepted:
 lda TY
 sta PY
 IF PLAYER_WALK
 jsr AdvancePlayerGait
 ENDIF
StepShot:
 lda Shot
 beq DoneGameplay
 IF F465
 lda MapSavedY
 bne F465WallCacheReady
 lda BX
 sta TX
 lda BY
 sta TY
F465WallCacheReady:
 ENDIF
 IF F44
 ; A separate projectile cadence: two ordered unit substeps per update.
 ; Existing wall/target routine clears Shot on first impact; never advance
 ; through that impact. Player movement still uses the original Dx/Dy.
 jmp F44DoubleStep
F44ShotSubstep:
 ENDIF
 ldx Direction
 lda BX
 clc
 adc Dx,x
 sta BX
 lda BY
 clc
 adc Dy,x
 sta BY
 IF F44=2
F44CheckPoint:
 IF F462
 ; Previous successful wall check in this same update, same static map.
 IF F465=0
 lda MapSavedY
 beq F462PointFull
 ENDIF
 lda BX
 eor TX
 cmp #4
 bcs F462PointFull
 lda BY
 eor TY
 cmp #8
 bcc F462PointTarget
F462PointFull:
 ENDIF
 ldy BY
 ELSE
 tay
 ENDIF
 lda BX
 jsr HitPoint
 bcs ShotHitWall
 IF F462
 lda BX
 sta TX
 lda BY
 sta TY
F462PointTarget:
 ENDIF
 jmp ShotTarget
ShotHitWall:
 lda #0
 sta Shot
DoneGameplay:
 rts

 ; The 8-pixel box must fit in the single X64..95 aperture.
VerticalDoor:
 lda PX
 cmp #64
 bcc OrdinaryDoorWall
 cmp #89
 bcs OrdinaryDoorWall
 IF POLISH
 lda RoomNumber
 and #1
 bne PolishBottomCheck
 lda PY
 cmp #9
 bcs OrdinaryDoorWall
 bcc PolishDoorCheckDone
PolishBottomCheck:
 lda PY
 cmp #159
 bcc OrdinaryDoorWall
PolishDoorCheckDone:
 ELSE
 lda PY
 IF TOP_DOOR
 cmp #9
 bcs OrdinaryDoorWall
 ELSE
 cmp #159
 bcc OrdinaryDoorWall
 ENDIF
 ENDIF
 lda KeyState
 cmp #2
 bne OrdinaryDoorWall
 lda Unlocked
 bne CrossDoor
 IF EVENT_PRIORITY
 ; Pending unlock, overwritten by Touch on death.
 lda #3
 sta RoomDone
 ELSE
 inc Unlocked
 IF ARCADE
 lda #3
 jsr ArcadeSound
 ENDIF
 ENDIF
 sec
 rts
CrossDoor:
 IF POLISH
 lda RoomNumber
 and #1
 bne PolishCrossBottom
 IF PLAYER_WALK
 jsr AdvancePlayerGait
 ENDIF
 dec PY
 bne DoorHandled
 beq PolishCrossDone
PolishCrossBottom:
 IF PLAYER_WALK
 jsr AdvancePlayerGait
 ENDIF
 inc PY
 lda PY
 cmp #168
 bcc DoorHandled
PolishCrossDone:
 ELSE
 IF TOP_DOOR
 dec PY
 bne DoorHandled
 ELSE
 inc PY
 lda PY
 cmp #168
 bcc DoorHandled
 ENDIF
 ENDIF
 inc RoomDone
 IF EVENT_PRIORITY
 sec
 rts
CommitExit:
 ENDIF
 IF ARCADE
 IF CURVE_AUDIO
 jsr StopAlarm
 ENDIF
 lda #4
 jsr ArcadeSound
 ENDIF
 IF F47
 IF SCOREFLOOR
 jsr SFAdd120 ; physical exit only, after existing event priority
 ELSE
 jsr F47CountAlive
 ENDIF
 jsr F47Commit
 jsr PolishBest
 jsr ArcadeLifeCheck
 ELSE
 IF F46=0
 lda #100
 jsr AddScore
 ENDIF
 ldx #NPCCount-1
Survivors:
 lda Life,x
 bpl NextSurvivor
 IF F46
 lda #45
 ELSE
 lda #15
 ENDIF
 jsr AddScore
NextSurvivor:
 dex
 bpl Survivors
 IF POLISH
 jsr PolishBest
 ENDIF
 ENDIF ; F47
 IF EVENT_PRIORITY
 jmp SkipUpdate
 ENDIF
DoorHandled:
 sec
 rts
OrdinaryDoorWall:
 clc
 rts

KeyPickup:
 lda KeyState
 cmp #1
 bne NoPickup
 IF F47
 ; CMP #1 equality supplies C=1. Prebias before subtracting key X.
 ; Successful CMP #15 supplies C=0 for prebiased Y. Modular predicate
 ; identical for every byte coordinate; SEC discards add carry.
 lda PX
 adc #6
 sec
 sbc KeyX
 cmp #15
 bcs NoPickup
 lda PY
 adc #8
 sec
 sbc KeyY
 cmp #17
 bcs NoPickup
 ELSE
 lda PX
 sec
 sbc KeyX
 clc
 adc #7
 cmp #15
 bcs NoPickup
 lda PY
 sec
 sbc KeyY
 clc
 adc #8
 cmp #17
 bcs NoPickup
 ENDIF
 inc KeyState
 IF ARCADE
 IF F47
 jmp F47PickupSound
 ELSE
 lda #2
 jsr ArcadeSound
 ENDIF
 IF F46=0
 lda #50
 jsr AddScore
 IF POLISH
 jsr PolishBest
 ENDIF
 ENDIF
 ELSE
 lda #50
 jsr AddScore
 lda #4
 sta AUDC0
 lda #12
 sta AUDF0
 lda #8
 sta AUDV0
 sta AudioTicks
 ENDIF
NoPickup:
 rts

 IF F47
; Count actual surviving actors. Death animation already counts as killed.
 IF SCOREFLOOR
; Absolute current P, packed BCD, not a signed delta.
SFAdd120:
 sed
 clc
 lda Life+4
 adc #$20
 sta Life+4
 lda BridgeX
 adc #1
 sta BridgeX
 lda XVSign
 adc #0
 sta XVSign
 jmp SFCapCheck
 ds $f301-*,0
 ELSE
F47CountAlive:
 ldy #0
 lda Life
 bpl F47Count1
 iny
F47Count1:
 lda Life+1
 bpl F47Count2
 iny
F47Count2:
 lda Life+2
 bpl F47Count3
 iny
F47Count3:
 lda Life+3
 bpl F47CountDone
 iny
F47CountDone:
 rts
 ENDIF
 ELSE
AddScore:
 IF ARCADE
 pha
 jsr ArcadeBCDAdd
 pla
 ENDIF
 clc
 adc Points
 sta Points
 bcc ScoreDone
 inc PointsHi
 IF FINAL_ARCADE
 bne ScoreDone
 jmp FinalScoreCap
 ENDIF
ScoreDone:
 IF ARCADE
 jmp ArcadeLifeCheck
 ELSE
 rts
 ENDIF
 ENDIF ; F47

ShotTarget:
 IF F464
 ; Wall-first caller has just accepted this actual point. MapSavedY=0
 ; only at first point. Cache earliest exact hit in up to four points.
 lda MapSavedY
 beq F464First
 bmi F464Done
 sec
 sbc #4
 sta MapSavedY
 cmp #8
 bcc F464Hit
F464Done:
 rts
F464Hit:
 eor #3
 and #3
 tax
 jmp F463TargetHit
F464First:
 IF F466>=2
 jmp F466UsePath
 ELSE
 IF F466
 lda NDir+4
 bne F466CachedPath
 jsr F464PathFirst
 lda MapSavedY
F466CachedPath:
 sta MapSavedY
 cmp #8
 bcc F464Hit
 rts
 ELSE
 jmp F464PathFirst
 ENDIF
 ENDIF
 ELSE
 IF F463
 ; First point: exclude the descending prefix whose Y distance cannot
 ; enter the hit box in any of the next three unit steps. Never revisit
 ; that proven-absent prefix in this update. Any remaining actor is
 ; checked with the original exact predicate, in descending priority.
 lda MapSavedY
 beq F463FirstPoint
 bmi F463NoTargets
 ldx BX
 ldy BY
 cmp #2
 bcc F463Check0
 beq F463ScanLast
 cmp #3
 bne F463Scan3
 jmp F463Check2
F463Scan3:
 jmp F463ScanFirst
F463FirstPoint:
 lda BY
 clc
 adc #3
 tay
 ldx #NPCCount-1
 jmp F463PrefixPrepare
F463NoTargets:
 rts
F463ScanLast:
 tya
 sec
 sbc NY+1
 cmp #9
 bcs F463Next1
 txa
 sec
 sbc NX+1
 cmp #8
 bcs F463Next1
 lda Life+1
 bpl F463Next1
 ldx #1
 bne F463TargetHit
F463Next1:
F463Check0:
 tya
 sec
 sbc NY+0
 cmp #9
 bcs F463Next0
 txa
 sec
 sbc NX+0
 cmp #8
 bcs F463Next0
 lda Life+0
 bpl F463Next0
 ldx #0
 beq F463TargetHit
F463Next0:
 rts
 ELSE
 IF F462
 ; First wall-clear point: prove that the entire remaining path (at
 ; most three unit steps on either axis) cannot reach any living actor.
 ; Unsigned modular envelope includes every exact hit even across wrap.
 ; If any actor could be hit, retain the original descending exact scan.
 lda MapSavedY
 bmi F462NoTarget
 bne F462ExactTarget
 lda BY
 clc
 adc #3
 sta Tile
 lda BX
 clc
 adc #3
 sta Sound
 ldx #NPCCount-1
F462EnvelopeLoop:
 lda Tile
 sec
 sbc NY,x
 cmp #15
 bcs F462EnvelopeNext
 lda Sound
 sec
 sbc NX,x
 cmp #14
 bcs F462EnvelopeNext
 lda Life,x
 bmi F462EnvelopeFound
F462EnvelopeNext:
 dex
 bpl F462EnvelopeLoop
 stx MapSavedY ; $ff: no possible target on this swept segment
F462NoTarget:
 rts
F462EnvelopeFound:
 lda #1
 sta MapSavedY
F462ExactTarget:
 ENDIF
 ldx #NPCCount-1
TargetLoop:
 IF F46
 ; Same hit predicate and actor order. Reject distant X before loading life.
 lda BX
 sec
 sbc NX,x
 cmp #8
 bcs NextTarget
 lda Life,x
 bpl NextTarget
 ELSE
 lda Life,x
 bpl NextTarget
 lda BX
 sec
 sbc NX,x
 cmp #8
 bcs NextTarget
 ENDIF
 lda BY
 sec
 sbc NY,x
 cmp #9
 bcs NextTarget
 ENDIF
 ENDIF ; F464
F463TargetHit:
 IF POLISH
 lda #24
 ELSE
 lda #8
 ENDIF
 sta Life,x
 IF CURVE_AUDIO
 jsr EndShotAlarm
 ELSE
 lda #0
 sta Shot
 ENDIF
 IF ARCADE
 lda #1
 jsr ArcadeSound
 ENDIF
 IF F46
 IF F47
 jmp F47KillPreview
 ELSE
 rts ; score changes only at committed exit
 ENDIF
; Reclaimed penalty code: extra ordered substep, only while active.
F46ExtraStep:
 jsr F44ShotSubstep
 lda Shot
 beq F46StepDone
 IF F46=1 && XV!=6
 lda FrameClock
 and #1
 beq F46StepDone
 ENDIF
 lda INTIM
 bmi F46StepDone ; do not add a substep on an expired timer
 cmp #25 ; keep at least 1600 cycles for NPC/contact/audio/return
 bcc F46StepDone
 jmp F44ShotSubstep
F46StepDone:
 rts
 ELSE
 sec
 lda Points
 sbc #30
 tay
 lda PointsHi
 sbc #0
 bcc ZeroPoints
 sta PointsHi
 sty Points
 IF ARCADE
 jmp ArcadeBCDSubtract
 ELSE
 rts
 ENDIF
ZeroPoints:
 lda #0
 sta Points
 sta PointsHi
 IF ARCADE
 sta ScoreBCD0
 sta ScoreBCD1
 sta ScoreBCD2
 ENDIF
 rts
 ENDIF
 IF F463=0
NextTarget:
 dex
 bpl TargetLoop
 rts
 ENDIF

DeathTicks:
 ldx #NPCCount-1
DeathLoop:
 lda Life,x
 bmi DeathNext
 beq DeathNext
 dec Life,x
 bne DeathNext
 cpx Carrier
 bne DeathNext
 lda NX,x
 sta KeyX
 lda NY,x
 sta KeyY
 IF EVENT_PRIORITY
 lda #3 ; dropped this update, not yet eligible for pickup
 ELSE
 lda #1
 ENDIF
 sta KeyState
DeathNext:
 dex
 bpl DeathLoop
 rts

; One actor budget per update. Patrol and hunt use the same four cardinal
; steps and the same full-box wall and inter-actor collision.
MoveNPC:
 IF POLISH
 IF FAST_TOUCH=0
 jmp UpdateNpc
 ENDIF
 ELSE
 lda FrameClock
 and #1
 beq UpdateNpc
 IF FINAL_ARCADE
 lda CapStart
 cmp #4
 bcc NpcBudgetDone
 cmp #8
 bcs UpdateNpc
 lda FrameClock
 and #2
 bne UpdateNpc
NpcBudgetDone:
 ENDIF
 rts
 ENDIF
UpdateNpc:
 ldx Quota
 IF F_FOUR=0
 stx Actor
 ENDIF
 IF MODE_XXIII
 ; Four opportunities per four consecutive active updates. A contiguous
 ; 60-frame sample splits evenly: 15 updates per actor, max stride 4.
 txa
 clc
 adc #1
 and #3
 sta Quota
 stx Actor
 ELSE
 inc Quota
 lda Quota
 cmp #5
 bcc QuotaValid
 lda #0
 sta Quota
QuotaValid:
 IF F_FOUR
 cpx #NPCCount
 bne FourActorUpdate
 rts ; explicit idle phase: preserves 12 movement opportunities/actor/60 frames
FourActorUpdate:
 stx Actor
 ENDIF
 ENDIF
 lda Life,x
 bmi NpcAlive
 rts
NpcAlive:
 lda NDir,x
 and #3
 sta TryDir
 lda Hunt
 beq StartAttempts
 IF ARCADE
 lda NDir,x
 bmi StartAttempts
 ELSE
 lda Blocked,x
 bne StartAttempts
 ENDIF
 lda PX
 sec
 sbc NX,x
 bcc HuntLeft
 sta Sound
 lda #0
 beq HuntCompare
HuntLeft:
 eor #255
 clc
 adc #1
 sta Sound
 lda #2
HuntCompare:
 sta TryDir

 lda PY
 sec
 sbc NY,x
 bcc HuntUp
 cmp Sound
 bcc StartAttempts
 lda #1
 bne HuntChoice
HuntUp:
 eor #255
 clc
 adc #1
 cmp Sound
 bcc StartAttempts
 lda #3
HuntChoice:
 sta TryDir
StartAttempts:
 IF F_AI
 jmp FChoose
 nop
 ELSE
 lda #2
 sta Retry
 ENDIF
TryMove:
 IF F465
 ldx Actor
 lda TryDir
 ora Sound
 tay
 jmp F465MoveReady
F465PrepareStride:
 ENDIF
 ldx Actor
F465PrepareStrideActor:
 ldy TryDir
F465StrideYReady:
 IF POLISH
 ; One scheduled actor per frame. A two-pixel cardinal displacement is
 ; safe when its start/end AABBs are valid: the intermediate box is
 ; contained in their union, and cannot tunnel through an 8x9 actor.
 ; Quota(5) and the phase period(4 or 2) are coprime.
 IF AGGRESSION
 IF B10 && LOGIC_MAP
 jmp AggressiveStride
 ds 5,$ea
F465MoveReady:
 ELSE
 jsr AggressiveStride
 IF F465
 tya
 and #12
 sta Sound ; stride is invariant across both attempts
F465MoveReady:
 ENDIF
 ENDIF
 ELSE
 lda CapStart
 cmp #4
 bcc NpcStrideReady
 jsr NpcStride
NpcStrideReady:
 ENDIF
 ENDIF
 lda NX,x
 clc
 adc CardinalX,y
 sta TX
 lda NY,x
 clc
 adc CardinalY,y
 sta TY
 IF F465 && F466=0
 lda TryDir
 lsr
 bcs F465NpcVertical
 lda TX
 eor NX,x
 cmp #4
 bcs F465NpcMapFull
 lda NX,x
 and #3
 bne F465NpcMapClear
 beq F465NpcMapFull
F465NpcVertical:
 lda TY
 eor NY,x
 cmp #8
 bcc F465NpcMapClear
F465NpcMapFull:
 ENDIF
 jsr HitBox
 bcs TryAnother
F465NpcMapClear:
 IF F462
 lda TX
 clc
 adc #7
 sta Tile
 lda TY
 clc
 IF F464
 adc #9
 ELSE
 adc #8
 ENDIF
 sta MapSavedY
 ENDIF
 IF F464
 ldx Actor
 jsr F464NpcPeerScan
 bcs TryAnother
F464NpcPeerClear:
 ELSE
 ldx #NPCCount-1
NpcOverlapLoop:
 cpx Actor
 beq NpcOverlapNext
 lda Life,x
 bpl NpcOverlapNext
 IF EVENT_PRIORITY
 ; Same modular AABB predicate, no JSR/RTS or carry normalization.
 IF F462
 IF F463
 lda MapSavedY
 sec
 sbc NY,x
 cmp #17
 bcs NpcOverlapNext
 lda Tile
 sec
 sbc NX,x
 ELSE
 lda Tile
 sec
 sbc NX,x
 cmp #15
 bcs NpcOverlapNext
 lda MapSavedY
 sec
 sbc NY,x
 ENDIF
 ELSE
 lda TX
 sec
 sbc NX,x
 clc
 adc #7
 cmp #15
 bcs NpcOverlapNext
 lda TY
 sec
 sbc NY,x
 clc
 adc #8
 ENDIF
 IF F463
 cmp #15
 ELSE
 cmp #17
 ENDIF
 bcc TryAnother
 ELSE
 jsr Overlap
 bcs TryAnother
 ENDIF
NpcOverlapNext:
 dex
 bpl NpcOverlapLoop
 ENDIF
 ldx Actor
 lda TX
 sta NX,x
 lda TY
 sta NY,x
 lda NDir,x
 IF POLISH
 eor #$10
 and #$1c
 ELSE
 and #$0c
 ENDIF
 ora TryDir
 IF F46
 jmp F46RememberSide
 ELSE
 sta NDir,x
 ENDIF
 IF ARCADE=0
 lda #0
 sta Blocked,x
 ENDIF
NpcDone:
 rts
TryAnother:
 IF F_AI
 jmp FRetry
 IF F44=0
 ds 5,$ea
 ENDIF
 ELSE
 inc TryDir
 lda TryDir
 and #3
 sta TryDir
 ENDIF
FRetryContinue:
 dec Retry
 bne TryMove
 ldx Actor
 lda NDir,x
 IF POLISH
 and #$1c
 ELSE
 and #$0c
 ENDIF
 ora TryDir
 IF ARCADE
 ora #$80
 sta NDir,x
 ELSE
 sta NDir,x
 lda #1
 sta Blocked,x
 ENDIF
 rts

; AABB result carry=1 if candidate overlaps the indexed live actor.
 IF EVENT_PRIORITY=0
Overlap:
 lda TX
 sec
 sbc NX,x
 clc
 adc #7
 cmp #15
 bcs NoOverlap
 lda TY
 sec
 sbc NY,x
 clc
 adc #8
 cmp #17
 bcs NoOverlap
 sec
 rts
NoOverlap:
 clc
 rts
 ENDIF

Touch:
 lda Hunt
 beq TouchDone
 IF F463
 lda PX
 clc
 adc #7
 sta Tile
 lda PY
 clc
 IF F464
 adc #9
 ELSE
 adc #8
 ENDIF
 sta MapSavedY
 ENDIF
 IF EVENT_PRIORITY=0
 lda PX
 sta TX
 lda PY
 sta TY
 ENDIF
 IF F464
 ldx #NPCCount
 jsr F464NpcPeerScan
 bcc TouchDone
 ELSE
 ldx #NPCCount-1
TouchLoop:
 lda Life,x
 bpl TouchNext
 IF FAST_TOUCH
 IF F463
 lda Tile
 sec
 sbc NX,x
 cmp #15
 bcs TouchNext
 lda MapSavedY
 sec
 sbc NY,x
 cmp #17
 bcs TouchNext
 ELSE
 ; Identical unsigned modular AABB predicate, inline to avoid JSR/RTS.
 IF EVENT_PRIORITY
 lda PX
 ELSE
 lda TX
 ENDIF
 sec
 sbc NX,x
 clc
 adc #7
 cmp #15
 bcs TouchNext
 IF EVENT_PRIORITY
 lda PY
 ELSE
 lda TY
 ENDIF
 sec
 sbc NY,x
 clc
 adc #8
 cmp #17
 bcs TouchNext
 ENDIF
 ELSE
 jsr Overlap
 bcc TouchNext
 ENDIF
 ENDIF ; F464 shared overlap
 dec Lives
 IF F465
 ; Exact V4 terminal event 5, with same TIA writes in original order.
 ; StopAlarm clears phase and channel1, then event 5 unconditionally replaces transient.
 lda #0
 sta AlarmTicks
 sta AUDV1
 sta AudioTicks
 IF F47
F47DeathRollback:
 IF SCOREFLOOR
 jsr F47InitPreview ; restore exact committed score before death rendering
 nop
 nop
 nop
 ELSE
 sta Life+4
 IF XV
 sta BridgeX
 sta XVSign
 ENDIF
 ENDIF
 ENDIF
 lda #$5c
 sta AudioTicks
 lda #12
 sta AUDC0
 IF AVSOUND & 2
 lda #8
 ELSE
 lda #19
 ENDIF
 sta AUDF0
 lda #8
 sta AUDV0
 lda #1
 sta Pressed
 jmp F45StartDeath
 ELSE
 IF ARCADE
 IF CURVE_AUDIO
 jsr StopAlarm
 ENDIF
 lda #5
 jsr ArcadeSound
 IF CURVE_AUDIO=0
 lda Lives
 ENDIF
 ENDIF
 IF FINAL_ARCADE
 lda #1
 sta Pressed
 IF F45
 jmp F45StartDeath
 ELSE
 lda #2
 sta RoomDone
 rts
 ENDIF
 ELSE
 beq TouchDone
 jsr InitRoom
 IF ARCADE
 jsr InitForms
 ENDIF
 rts
 ENDIF
 ENDIF ; F465 terminal event
 IF F464=0
TouchNext:
 dex
 bpl TouchLoop
 ENDIF
TouchDone:
 rts

 IF CURVE_AUDIO=0
CardinalX:
 byte 1,0,255,0
 IF POLISH
 byte 2,0,254,0
 IF AGGRESSION
 IF AGGRESSION=5
 byte 3,0,253,0
 ELSE
 byte AGGRESSION,0,256-AGGRESSION,0
 ENDIF
 ENDIF
 ENDIF
CardinalY:
 byte 0,1,0,255
 IF POLISH
 byte 0,2,0,254
 IF AGGRESSION
 IF AGGRESSION=5
 byte 0,3,0,253
 ELSE
 byte 0,AGGRESSION,0,256-AGGRESSION
 ENDIF
 ENDIF
 ENDIF

 ENDIF
 IF CURVE_AUDIO
EndShotAlarm:
 lda #0
 sta Shot
 IF FAST_TOUCH
 ; MUSIC_V4 already returns on both life branches. A kill always clears Shot.
 rts
 ELSE
 lda Life
 ora Life+1
 ora Life+2
 ora Life+3
 IF F_FOUR=0
 ora Life+4
 ENDIF
 bmi AlarmSurvivor
 IF MUSIC_V4
 ; Bass returns to patrol on the next tick; preserve phase and let kill cue play.
 rts
 nop
 nop
 ELSE
 jmp StopAlarm
 ENDIF
AlarmSurvivor:
 rts
 ENDIF
 ENDIF
; Six points cover the 8x9 box in this 4x8 tile grid.
 IF FAST_TOUCH
HitBox = FastBoxBody
 ELSE
HitBox:
 IF HEALTH_FAST_COLLISION && ARCADE && LOGIC_MAP
 jmp HealthHitBox
 IF FINAL_ARCADE=0
 IF HEALTH_FAST_SPAWN
 include "health_spawn_modulo.inc"
 ELSE
 ds 36,0
 ENDIF
 ENDIF
 ELSE
 ldy TY
 jsr HitEdge
 bcs BoxDone
 lda TY
 clc
 adc #8
 tay
HitEdge:
 lda TX
 jsr HitPoint
 bcs BoxDone
 lda TX
 clc
 adc #4
 jsr HitPoint
 bcs BoxDone
 lda TX
 clc
 adc #7
 jmp HitPoint
BoxDone:
 rts

 ENDIF
 ENDIF
; A=x, Y=y. Carry indicates solid. Preserve Y.
HitPoint:
 IF MAP_COLLISION
 jmp MapEnter
 ENDIF
 cmp #160
 bcs Wall
 cpy #176
 bcs Wall
 IF F462
 lsr
 lsr
 tax
 IF F466>=3
 tya
 lsr
 lsr
 ora #1
 tay
F466PointRow:
 lda (MapPtr),y
 bmi F466PointSpecial
 ELSE
 IF F466>=2
 tya
 lsr
 lsr
 lsr
 ELSE
 lda RowOffset,y
 ENDIF
 clc
 adc #21
 tay
 lda (MapPtr),y
 bmi Wall
 ENDIF
 clc
 adc ColumnByte,x
 tay
 lda ColumnMask,x
 and F462PointDict,y
 beq IndexedOpen
 sec
 rts
 IF F466>=3
F466PointSpecial:
 cmp #255
 bne Wall
 cpx #1
 bcc Wall
 cpx #39
 bcs Wall
 clc
 rts
 ENDIF
 ELSE
 tax
 lda ColumnByte,x
 clc
 adc RowOffset,y
 ENDIF
 IF PROGRESSION && LOGIC_MAP
 IF F461=0
 sty MapSavedY
 ENDIF
 tay
 IF FAST_BOX && F462=0
 txa
 and #31
 tax
 ENDIF
 lda ColumnMask,x
 and (MapPtr),y
 beq IndexedOpen
IndexedWall:
 IF F461=0
 ldy MapSavedY
 ENDIF
 sec
 rts
IndexedOpen:
 IF F461=0
 ldy MapSavedY
 ENDIF
 clc
 rts
 ELSE
 sta Tile
 lda ColumnMask,x
 IF LOGIC_MAP
 ldx RoomNumber
 beq ReadRoomA
 dex
 beq ReadRoomB
 dex
 beq ReadRoomC
 dex
 bne Wall
 ldx Tile
 and CollisionD_OPEN_01,x
 jmp HitTest
ReadRoomB:
 ldx Tile
 and CollisionB_OPEN_02,x
 jmp HitTest
ReadRoomC:
 ldx Tile
 and CollisionC_OPEN_01,x
 jmp HitTest
ReadRoomA:
 ENDIF
 ldx Tile
 and Collision,x
HitTest:
 beq Open
 ENDIF
Wall:
 sec
 rts
Open:
 clc
 rts

Dx:
 byte 0,0,0,0,255,255,255,255,1,1,1,1,0,0,0,0
Dy:
 byte 0,255,1,0,0,255,1,0,0,255,1,0,0,255,1,0

 include "collision.inc"
 ENDIF
