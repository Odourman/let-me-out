; Peak actually earned score, retained over console reset / new game.
PolishBest:
 lda ScoreBCD2
 cmp Best2
 bcc BestDone
 bne BestStore
 lda ScoreBCD1
 cmp Best1
 bcc BestDone
 bne BestStore
 lda ScoreBCD0
 cmp Best0
 bcc BestDone
 beq BestDone
BestStore:
 lda ScoreBCD0
 sta Best0
 lda ScoreBCD1
 sta Best1
 lda ScoreBCD2
 sta Best2
BestDone:
 rts
