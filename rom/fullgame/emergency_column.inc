; Compute the upcoming vertical endpoint for the player's current Y sign.
; Actual TryDir must match this sign at BZChoose; sign changes do not bypass.
; TX = down endpoint + 9; $de = current Y + 9; Tile = exact stride.
EmergencyPeer:
 ldy #$80
 lda PY
 cmp Tmp
 bcs EmergencyDown
 ldy #$c0
 lda $de
 sec
 sbc Tile
 bne EmergencyEndpoint
EmergencyDown:
 lda TX
EmergencyEndpoint:
 sta MapSavedY
 ; Carry set for both valid signed endpoint computations.
 sbc #17
 jmp EmergencyBounds
