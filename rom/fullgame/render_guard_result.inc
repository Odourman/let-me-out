; Bank0 returns C=1 only for the conservative guard. No extra stack.
RGResult:
 bcc RGDefault3
 jmp BZChooseEnd
RGDefault3:
 jmp BZChooseOriginal
