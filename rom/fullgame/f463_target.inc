 IF F464
; X is self index, or NPCCount for player contact. Exact fixed-address peer scan.
F464NpcPeerScan:
 cpx #3
 beq F464PeerNext3
 lda Life+3
 bpl F464PeerNext3
 lda Tile
 sec
 sbc NX+3
 cmp #15
 bcs F464PeerNext3
 lda MapSavedY
 sbc NY+3
 cmp #17
 bcc F464PeerBlockedHigh
F464PeerNext3:
 cpx #2
 beq F464PeerNext2
 lda Life+2
 bpl F464PeerNext2
 lda Tile
 sec
 sbc NX+2
 cmp #15
 bcs F464PeerNext2
 lda MapSavedY
 sbc NY+2
 cmp #17
 bcc F464PeerBlockedHigh
F464PeerNext2:
 jmp F464NpcPeerLow
F464PeerBlockedHigh:
 sec
 rts
 IF EMERGENCY
EmergencyScan:
 jsr F464NpcPeerScan
 bcs EmergencyScanReject
 jmp EmergencySet
EmergencyScanReject:
 jmp BZPrepDone
 ENDIF
 ELSE
; First half of exact descending target scan, in formerly unused map slot.
F463ScanFirst:
 tya
 sec
 sbc NY+3
 cmp #9
 bcs F463Next3
 txa
 sec
 sbc NX+3
 cmp #8
 bcs F463Next3
 lda Life+3
 bpl F463Next3
 ldx #3
 jmp F463TargetHit
F463Next3:
F463Check2:
 tya
 sec
 sbc NY+2
 cmp #9
 bcs F463Next2
 txa
 sec
 sbc NX+2
 cmp #8
 bcs F463Next2
 lda Life+2
 bpl F463Next2
 ldx #2
 jmp F463TargetHit
F463Next2:
 jmp F463ScanLast
F463PrefixPrepare:
 lda BX
 clc
 adc #3
 sta Sound
 jmp F463Prefix
 ENDIF
