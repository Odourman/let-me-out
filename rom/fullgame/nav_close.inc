; NAV1: fixed central cross corridor, exact map-safe vertical spines.
; All spines and classification proven against full 8x9 anchor geometry.
; Called only after cache and BZ precomputation, no persistent bytes.
 ORG $ff09
NavMain:
 IF NAV>=2
 ; Hybrid: direct horizontal chase within the same full-box row.
 lda TX
 cmp TY
 beq NavSame
 lda NY,x
 eor #80 ; 80..95 is a common free horizontal corridor
 cmp #16
 bcs NavMiddle
 lda TX
 bne NavTargetX
NavMiddle:
 lda #80
 bne NavTargetY
NavSame:
 lda PY
 eor NY,x
 and #$f8
 bne NavPlayerY
 IF NAV=3
 jmp NavReturn ; same connected row: release sticky detour, direct pursuit
 ELSE
 lda PX
 bne NavTargetX
 ENDIF
NavPlayerY:
 lda PY
 ELSE
 lda NY,x
 cmp #72
 bcc NavOutside
 cmp #96
 bcs NavOutside
 lda TX
 cmp TY
 bne NavTargetX
NavOutside:
 lda TX
 cmp TY
 bne NavMiddle
 lda PY
 cmp NY,x
 bne NavTargetY
 lda PX
 bne NavTargetX
NavMiddle:
 lda #80
 ENDIF
NavTargetY:
 sta Tmp
 lda TY
 cmp NX,x
 bne NavTargetX
 lda Tmp
 sec
 sbc NY,x
 ldy #$90
 bcs NavEncode
 ldy #$b0
 bne NavNegate
NavTargetX:
 sec
 sbc NX,x
 ldy #$80
 bcs NavEncode
 ldy #$a0
NavNegate:
 eor #255
 adc #1
NavEncode:
 ; short residuals need unit stride to avoid oscillation.
 cmp #4
 tya
 bcs NavLong
 ora #$40
NavLong:
 ora PlanOrigin
 sta PlanOrigin
 jmp NavReturn
NavLane:
 ldy RoomNumber
 cmp NavLeft,y
 bcc NavL
 cmp NavRight,y
 bcs NavR
 cpy #1
 bne NavC
 cmp #76
 lda #68
 bcc NavLaneDone
 lda #84
 rts
 IF * > $ff76
 ERR
 ENDIF
