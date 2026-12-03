"""Multi-band compatible horizontal pair plus independent lower band.
Native frame injection only; legal logical boxes and no mask modifications."""
from pathlib import Path
p=Path('health-d3/tools/raster_lab.py');s=p.read_text()
replacement="""def corpus():
 rng=random.Random(632781)
 for room,g in enumerate(maps):
  legal=[(x,y) for y in range(8,160) for x in range(4,149) if walkable(g,(x,y))]
  legalset=set(legal)
  for dx in (16,32,64):
   first=[q for q in legal if q[1]<105 and (q[0]+dx,q[1]) in legalset]
   for form in range(4):
    a=rng.choice(first);b=(a[0]+dx,a[1])
    below=[q for q in legal if q[1]>=a[1]+24]
    c=rng.choice(below)
    fourth=[q for q in legal if abs(q[1]-c[1])>=24 and q[1]>=a[1]+24]
    for count in (3,4):
     actors=[a,b,c]
     if count==4:
      if not fourth:continue
      actors.append(rng.choice(fourth))
     player=rng.choice([q for q in legal if all(abs(q[0]-x)>12 or abs(q[1]-y)>20 for x,y in actors)])
     forms=[form,form,(form+1)%4,(form+2)%4][:count]
     yield f'{room}-multi-{dx}-{form}-{count}',room,player,actors,forms,False,{0xae:0}
"""
s=s[:s.index('def corpus():')]+replacement+s[s.index("record('identity',rom_sha256="):]
Path('health-d3/tools/multi_raster.py').write_text(s)
