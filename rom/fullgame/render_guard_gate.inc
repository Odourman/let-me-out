; Never override a non-vetoed direction. Do not spend the extra time on an expired timer.
RGGate:
 lda TryDir
 lsr
 bcc RGDefault2
 bit $0285
 bmi RGDefault2
 lda INTIM
 cmp #25
 bcc RGDefault2
 jmp RGSwitch
RGDefault2:
 jmp BZChooseOriginal
