"""Independent adversarial actual-ROM planner differential, including two stack parities."""
import sys,json,random
from pathlib import Path
src=Path('tests/final-d3/planner_equivalence.py').read_text().split('fixture=')[0]
src=src.replace('m.sp=0xfd','m.sp=SP').replace('b[0x1fe]=0x34;b[0x1ff]=0x12','b[0x100+SP+1]=0x34;b[0x100+SP+2]=0x12').replace('m.sp==255','m.sp==SP+2')
exec(src)
rng=random.Random(7376201390);n=0;counts=set();saves=[]
for room in range(4):
 for clock in (0,1,2,58,59):
  for mask in range(32):
   for shot in (0,1):
    for key in (0,1):
     for equal in (False,True):
      ram=[rng.randrange(256) for _ in range(128)];ram[0]=74;ram[1]=rng.choice((0,8,82,159,167));ram[2]=rng.choice((8,136));ram[4]=shot;ram[5]=74;ram[6]=rng.choice((8,81,158,167));ram[0x10]=clock;ram[0x3a]=room;ram[0x2e]=4;ram[0x2f]=key;ram[0x30]=74;ram[0x31]=rng.choice((8,82,159))
      for j in range(5):
       ram[0x11+j]=[4,35,74,111,148][j];ram[0x16+j]=82 if equal else [8,36,82,128,159][j];ram[0x1b+j]=rng.randrange(32)|rng.choice((0,128));ram[0x20+j]=255 if mask>>j&1 else rng.choice((0,1,12,13,24))
      if key:ram[0x24]=0
      for SP in (0xfc,0xfd):
       a,ac,ast=run(old,ram,2);b,bc,bst=run(d3,ram,1);assert a==b,(n,a,b);assert ast==bst;(counts.add(a['PlanCount']));saves.append(ac-bc);n+=1
print(json.dumps({'cases':n,'stack_initial_parities':['fc','fd'],'queue_counts':sorted(counts),'minimum_saved_cycles':min(saves),'maximum_saved_cycles':max(saves),'status':'exact relevant queue/protected RAM/F6-return equivalence','scope':'injected range/edge states; not natural reachability or TIA'}))
