; Private helper in the old HitBox allocation. Return A and Y = input mod 7.
HealthSpawnModulo:
 cmp #224
 bcc HealthSpawn112
 sbc #224
HealthSpawn112:
 cmp #112
 bcc HealthSpawn56
 sbc #112
HealthSpawn56:
 cmp #56
 bcc HealthSpawn28
 sbc #56
HealthSpawn28:
 cmp #28
 bcc HealthSpawn14
 sbc #28
HealthSpawn14:
 cmp #14
 bcc HealthSpawn7
 sbc #14
HealthSpawn7:
 cmp #7
 bcc HealthSpawnDone
 sbc #7
HealthSpawnDone:
 tay
 rts
