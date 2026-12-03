 processor 6502
VSYNC=$00
VBLANK=$01
WSYNC=$02
COLUBK=$09
INPT4=$0c
INPT5=$0d
SWCHA=$0280
SWACNT=$0281
SWBCNT=$0283
DIRS=$80
FIREL=$81
FIRER=$82
 ORG $f000
Start:
 sei
 cld
 ldx #$ff
 txs
 lda #0
 sta SWACNT
 sta SWBCNT
 ldx #$2c
ClearTIA:
 sta 0,x
 dex
 bpl ClearTIA
Frame:
 lda #2
 sta VBLANK
 sta VSYNC
 ldx #3
SyncLines:
 sta WSYNC
 dex
 bne SyncLines
 lda #0
 sta VSYNC
 lda SWCHA
 eor #$ff
 sta DIRS
 lda INPT4
 sta FIREL
 lda INPT5
 sta FIRER
 ldx #37
BlankLines:
 sta WSYNC
 dex
 bne BlankLines
 lda #0
 sta VBLANK
 ldx #0
Band:
 cpx #4
 beq ReadL
 cpx #9
 beq ReadR
 lda DIRS
 and Masks,x
 bne On
 jmp Off
ReadL:
 lda FIREL
 bpl On
 bmi Off
ReadR:
 lda FIRER
 bpl On
Off:
 lda #$06
 cpx #5
 bcc Paint
 lda #$86
 bne Paint
On:
 lda #$ca
Paint:
 sta COLUBK
 ldy #18
BandLines:
 sta WSYNC
 dey
 bne BandLines
 lda #0
 sta COLUBK
 sta WSYNC
 inx
 cpx #10
 bne Band
 sta WSYNC
 sta WSYNC
 lda #2
 sta VBLANK
 ldx #30
Overscan:
 sta WSYNC
 dex
 bne Overscan
 jmp Frame
Masks:
 byte $10,$20,$40,$80,0,$01,$02,$04,$08,0
 ORG $fffa
 word Start,Start,Start
