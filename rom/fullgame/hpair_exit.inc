HPairExit:
 sta WSYNC
 lda #0
 sta NUSIZ1
 sta GRP1
 IF HKEY
 sta ENAM0
 ENDIF
 lda (P0Ptr),y
 sta GRP0
 iny
 jmp RoomQueueCheck
