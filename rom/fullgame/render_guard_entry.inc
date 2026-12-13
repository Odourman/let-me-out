; First reject non-hunt, remembered walls, projectile and floor/fresh key.
; All values are the actual post-Gameplay/DeathTicks state.
RGEntry:
 lda Hunt
 beq RGDefault1
 lda Shot
 bne RGDefault1
 lda KeyState
 and #$fd
 bne RGDefault1
 ldx Actor
 lda NDir,x
 bmi RGDefault1
 jmp RGGate
RGDefault1:
 jmp BZChooseOriginal
