; DUAL COST, isolated test only. Full columns stay in bank 2; partial
; columns reuse exact bank 0 interval logic with class already resolved.
; Legal state invariant: PX/PY and live NX/NY are map-valid 8x9 anchors.
; EmergencyBounds already checked the signed endpoint+9 in [17,168].
 ORG $fe6d
DualModHigh:
 cpx #233
 bcs DualModUpper
 lda FinalModLow-105,x
 rts
DualModUpper:
 lda FinalModLow-210,x
 rts
DualDispatch:
 ; Only apply a one-tick *comparison credit* per proven removed WSYNC
 ; line (76 cycles). INTIM itself is untouched. Account for all cost of
 ; this dispatch in the assembled path bound. If PlanCount=0 the suffix
 ; is shorter still; otherwise QueueX<138 implies <=8 coarse iterations.
 bcs DualNoQueueCredit
 inc TX
DualNoQueueCredit:
 lda Shot
 beq DualNoShotCredit
 ; BX<47 implies <=2 successful coarse iterations before player setup.
 lda BX
 cmp #47
 bcs DualNoShotCredit
 inc TX
DualNoShotCredit:
 lda NX,x
 cmp #77
 bcc DualFolded
 lda #152
 sbc NX,x
DualFolded:
 cmp #4
 bcc DualReject
 cmp #77
 bcs DualReject
 ; RoomNumber is initialized and selected by FinalNextRoom in 0..3.
 ; Same valid-state invariant used by the frozen corridor and map service.
 ldy RoomNumber
 cmp DualOuter,y
 bcc DualFull
 cmp DualCenter,y
 bcs DualFull
 cmp DualMiddle,y
 bcc DualPartial
 tya
 ora #4
 tay
DualPartial:
 ldx Shot
 lda TX
DualPartialCompare:
 cmp DualPartialMin,x
 bcc DualReject
 jmp CorridorSwitch
DualFull:
 ldy Shot
 lda TX
DualFullCompare:
 cmp DualFullMin,y
 bcc DualReject
 ; Admitted CMP DualFullMin,y has C=1, unchanged by LDA.
 ; ADC #6 + carry gives the identical endpoint NX+7.
 lda NX,x
 adc #6
 sta Tile
 jsr F464NpcPeerScan
 bcs DualReject
 lda TY
 ora PlanOrigin
 sta PlanOrigin
 jmp FinalPlanReturn
DualReject:
 jmp BZPrepDone
DualOuter:
 byte 25,37,13,37
DualMiddle:
 byte 36,48,45,52
DualCenter:
 byte 56,77,60,72
DualFullMin:
 byte 14,16
DualPartialMin:
 byte 16,18
 IF * > $feed
 ERR
 ENDIF
