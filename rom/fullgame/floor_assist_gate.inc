; Limit the trial to the natural player band after the drop.
R2FloorAssistGate:
 lda PY
 cmp #151
 bne RejectCap
 lda #136
 jmp AssistSetSplit
