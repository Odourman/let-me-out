"""Build the native raster oracle with a deterministic exact-copy fixture corpus."""
from pathlib import Path
p=Path('health-d3/tools/raster_lab.py')
s=p.read_text()
replacement="""def corpus():
 rng=random.Random(652716)
 for room,g in enumerate(maps):
  legal=[(x,y) for y in range(8,160) for x in range(4,149) if walkable(g,(x,y))]
  pool=set(legal)
  for dx in (16,32,64):
   pairs=[(q,(q[0]+dx,q[1])) for q in legal if (q[0]+dx,q[1]) in pool]
   for form in range(8):
    rng.shuffle(pairs)
    for a,b in pairs:
     choices=[q for q in legal if q[1]==a[1] and abs(q[0]-a[0])>=9 and abs(q[0]-b[0])>=9]
     if choices:break
    else:raise RuntimeError('no three legal same-Y boxes')
    player=rng.choice(choices)
    # No extra actor in same slot: both actors have exactly the same 8x9 mask.
    yield f'{room}-dx{dx}-form{form}',room,player,[a,b],(form,form),False,{0xae:0}
    # Nonmatching-mask control. No duplicate is legal.
    if form==0:yield f'{room}-dx{dx}-different',room,player,[a,b],(0,1),False,{0xae:0}
"""
s=s[:s.index('def corpus():')]+replacement+s[s.index("record('identity',rom_sha256="):]
Path('health-d3/tools/f_pair_raster.py').write_text(s)
