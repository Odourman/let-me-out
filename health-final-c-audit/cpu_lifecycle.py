# CPU-only instruction observations with real F6 hotspots and mirrored RIOT.
exec(open(__file__.replace('cpu_lifecycle.py','cpu_audit.py')).read().split('s=1;seen=')[0])
for room in range(4):
 for tier in range(12):
  b[0xba]=room;b[0xa9]=tier;b[0xb3]=1;b[0xad]=123;b[0xe4]=45
  call('FinalNextRoom');assert b[0xba]in range(4) and b[0xba]!=room and b[0xa9]==min(11,tier+1)
  b[0xba]=room;b[0xa9]=tier;b[0xb3]=2;b[0xad]=123;b[0xe4]=45
  call('FinalNextRoom');assert b[0xba]!=room and b[0xa9]==tier
print(json.dumps(dict(test='endless_progression',cases=96,death_does_not_increment=True,no_immediate_repeat=True,cap=11)))
# Earn every extra life, recross same boundary, check once-only gate.
b[0xac]=3;b[0xe3]=0
for threshold in range(500,65501,1000):
 for a in range(2):
  n=threshold-15;st=f'{n:06d}';b[0xaa]=n&255;b[0xab]=n>>8
  for addr,val in zip((0xe0,0xe1,0xe2),(int(st[4:6],16),int(st[2:4],16),int(st[:2],16))):b[addr]=val
  old=b[0xac];call('AddScore',A=15);assert b[0xac]==old+(a==0),(threshold,a,b[0xac],old)
assert b[0xac]==69
print(json.dumps(dict(test='extra_life',thresholds=66,recrosses=66,max_earned_lives=69)))
# Real Gameplay exit call chain. Synthetic outer return represents LogicUpdate JSR Gameplay.
b[0x280]=0xef;b[0x0c]=0x80
for ad,val in {0x80:74,0x81:1,0xba:0,0xa9:0,0xac:3,0xaf:2,0xb2:1,0x84:0,0xaa:0,0xab:0,0xe0:0,0xe1:0,0xe2:0,0xe3:0,**{0xa0+i:255 for i in range(5)}}.items():b[ad]=val
b[0x280]=0xef # UP active-low nibble0001.
cycles,depth=call('Gameplay');print(json.dumps(dict(test='cpu_exit_stack',cycles=cycles,depth=depth,score=b[0xaa],SP=c.sp)))
