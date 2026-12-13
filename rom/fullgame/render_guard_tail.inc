; Exact sufficient subset of map clearance: fully open folded columns.
 ORG $ffb8
RGRay:
 lda Tmp
 cmp #77
 bcc RGFolded
 lda #152
 sec
 sbc Tmp
RGFolded:
 cmp #4
 bcc RGRayFail
 ldy RoomNumber
 cmp RGFirst,y
 bcc RGRayPass
 cmp RGLast,y
 bcc RGRayFail
 jmp RGRayPass
 IF * > $ffd6
 ERR
 ENDIF
 ORG $ffd6
 jmp RGScan
RGRayPass:
 lda PY
 cmp #8
 bcc RGRayFail
 cmp #160
 bcs RGRayFail
 jmp RGPass
RGRayFail:
 jmp RGFail
RGFirst:
 byte 25,37,13,37
RGLast:
 byte 56,77,60,72
 IF * > $fff6
 ERR
 ENDIF
