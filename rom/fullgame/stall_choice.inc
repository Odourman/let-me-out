; XVIII v2: bounded greedy vertical passage through a render-only band.
; All existing physical checks, stride, retry and quota remain unchanged.
; Preserve patrol, wall-follow memory and horizontal pursuit.
StallChoice:
 lda Hunt
 beq StallDefault
 lda TryDir
 lsr
 bcc StallDefault
 ldx Actor
 lda NDir,x
 bmi StallDefault
 lda PX
 sec
 sbc NX,x
 jmp StallAligned
StallDefault:
 jmp BZChooseOriginal
