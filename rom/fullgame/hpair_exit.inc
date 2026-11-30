HPairExit:
 sta WSYNC
 IF FIVE
FiveExitSynced:
 ENDIF
 lda #0
 sta NUSIZ1
 sta GRP1
 IF HKEY
 sta ENAM0
 ENDIF
 lda (P0Ptr),y
 sta GRP0
 IF UNIFIED
 inx
 lda QueueY,x
 sta NextQueueY
 ENDIF
 iny
 jmp RoomQueueCheck
