; Each compensated indirect read takes exactly the same number of
; CPU cycles whether or not its effective address crosses a page.
; The branch to the following instruction costs 3c for no-cross,
; 2c for cross. No HMOVE; each RESP1 triggers a NUSIZ1 secondary copy.
HPairLoop:
 sta WSYNC
HPairBody:
 tya
 clc
 adc P0Ptr
 lda (P0Ptr),y
 bcc RetrigP0
RetrigP0:
 sta GRP0
 tya
 clc
 adc P1Ptr
 lda (P1Ptr),y
 bcc RetrigLeft
RetrigLeft:
 sta GRP1
RetrigLeftStrobe:
 sta RESP1
 tya
 clc
 adc HPairPtr
 lda (HPairPtr),y
 bcc RetrigRight
RetrigRight:
 sta GRP1
RetrigRightStrobe:
 sta RESP1
 iny
 cpy HPairEnd
 bne HPairLoop
 jmp HPairExit
CapGlyph = HPairBody
