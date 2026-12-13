; Conservative, sufficient physical clearance: every living peer must
; have a nonintersecting horizontal AABB. No change to physical collision.
; Y holds the moving actor's right edge. Life>=128 is original live test.
EmergencyPeer:
 cpx Quota
 beq EmergencyPeerNext
 lda Life,x
 bpl EmergencyPeerNext
 tya
 sec
 sbc NX,x
 cmp #15
 bcc EmergencyPeerReject
EmergencyPeerNext:
 dex
 bpl EmergencyPeer
 jmp EmergencySet
EmergencyPeerReject:
 jmp BZPrepDone
