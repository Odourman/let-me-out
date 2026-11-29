; F6 logic-bank five-row P1 double-RESP runtime event. Enter on the
; setup raster row AFTER the video bank executed WSYNC and switched banks.
; Sprite bytes and missile flags were predecoded by R2PlanEntry in VBLANK.
R2EventPreSync:
 lda R2SetupP0
 sta GRP0
 lda R2SetupSM
 sta GRP1
 lda #0
 cpy BLine
 bne R2EventSetupNoShot
 lda #2
R2EventSetupNoShot:
 sta ENAM0
 jmp R2EventRow0

R2EventRow0:
 sta WSYNC
 lda R2ShotRow0
 sta ENAM0
 lda R2P0Row0
 sta GRP0
 lda R2SMRow0
 sta GRP1
 ldy #$70
 ldx #1
 stx NUSIZ1
 bit Tmp
 nop
 sta RESP1
 ldx #$1e
 nop
 nop
 nop
 sta RESP1
 sty GRP1
 stx COLUP1
 lda #0
 sta NUSIZ1
 lda #$0e
 sta COLUP1

R2EventRow1:
 sta WSYNC
 lda R2ShotRow1
 sta ENAM0
 lda R2P0Row1
 sta GRP0
 lda R2SMRow1
 sta GRP1
 ldy #$50
 ldx #1
 stx NUSIZ1
 bit Tmp
 nop
 sta RESP1
 ldx #$1e
 nop
 nop
 nop
 sta RESP1
 sty GRP1
 stx COLUP1
 lda #0
 sta NUSIZ1
 lda #$0e
 sta COLUP1

R2EventRow2:
 sta WSYNC
 lda R2ShotRow2
 sta ENAM0
 lda R2P0Row2
 sta GRP0
 lda R2SMRow2
 sta GRP1
 ldy #$7e
 ldx #1
 stx NUSIZ1
 bit Tmp
 nop
 sta RESP1
 ldx #$1e
 nop
 nop
 nop
 sta RESP1
 sty GRP1
 stx COLUP1
 lda #0
 sta NUSIZ1
 lda #$0e
 sta COLUP1

R2EventRow3:
 sta WSYNC
 lda R2ShotRow3
 sta ENAM0
 lda R2P0Row3
 sta GRP0
 lda R2SMRow3
 sta GRP1
 ldy #$24
 ldx #1
 stx NUSIZ1
 bit Tmp
 nop
 sta RESP1
 ldx #$1e
 nop
 nop
 nop
 sta RESP1
 sty GRP1
 stx COLUP1
 lda #0
 sta NUSIZ1
 lda #$0e
 sta COLUP1

R2EventRow4:
 sta WSYNC
 lda R2ShotRow4
 sta ENAM0
 lda R2P0Row4
 sta GRP0
 lda R2SMRow4
 sta GRP1
 ldy #$4
 ldx #1
 stx NUSIZ1
 bit Tmp
 nop
 sta RESP1
 ldx #$1e
 nop
 nop
 nop
 sta RESP1
 sty GRP1
 stx COLUP1
 lda #0
 sta NUSIZ1
 lda #$0e
 sta COLUP1

R2EventFinish:
 ; Last row is explicitly cycle 76 including the final WSYNC.
 ldy R2ResumeY
 ldx #0
 lda #0
 sta NextQueueY
 sta AssistRow
 sta WSYNC
 ; Resume via normal F6 VideoBank trampoline, mode still 2.
 jmp VideoBank
