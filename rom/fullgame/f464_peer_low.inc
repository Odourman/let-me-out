F464NpcPeerLow:
 cpx #1
 beq F464PeerNext1
 lda Life+1
 bpl F464PeerNext1
 lda Tile
 sec
 sbc NX+1
 cmp #15
 bcs F464PeerNext1
 lda MapSavedY
 sbc NY+1
 cmp #17
 bcc F464PeerBlockedLow
F464PeerNext1:
 cpx #0
 beq F464PeerNext0
 lda Life+0
 bpl F464PeerNext0
 lda Tile
 sec
 sbc NX+0
 cmp #15
 bcs F464PeerNext0
 lda MapSavedY
 sbc NY+0
 cmp #17
 bcc F464PeerBlockedLow
F464PeerNext0:
 clc
 rts
F464PeerBlockedLow:
 sec
 rts
