"""Deterministic legal four-NPC two-band fixtures, player lower/upper.
Each two-NPC band uses different native masks. No horizontal-copy assumption."""
from pathlib import Path
p=Path('health-d3/tools/raster_lab.py')
s=p.read_text()
replacement="""def corpus():
 rng=random.Random(652717)
 for room,g in enumerate(maps):
  legal=[(x,y) for y in range(8,160) for x in range(4,149) if walkable(g,(x,y))]
  for layout in range(12):
   found=False
   for trial in range(2000):
    y1=rng.randrange(24,78);y2=rng.randrange(y1+20,127)
    g1=[q for q in legal if q[1]==y1];g2=[q for q in legal if q[1]==y2]
    if not g1 or not g2:continue
    a=rng.choice(g1);b=rng.choice(g1);c=rng.choice(g2);d=rng.choice(g2)
    if abs(a[0]-b[0])<9 or abs(c[0]-d[0])<9:continue
    players=[q for q in legal if q[1]>=y2+18] if layout<8 else [q for q in legal if q[1]<=y1-18]
    if not players:continue
    player=rng.choice(players);found=True;break
   assert found,(room,layout)
   yield f'{room}-tail-{layout}',room,player,[a,b,c,d],(0,1,2,3),False,{0xae:3}
"""
s=s[:s.index('def corpus():')]+replacement+s[s.index("record('identity',rom_sha256="):]
Path('health-d3/tools/tail_raster.py').write_text(s)
