import json,re,pathlib,sys
root=pathlib.Path(sys.argv[1]);expected={x['id']:x for x in map(json.loads,pathlib.Path(sys.argv[2]).read_text().splitlines())};res=[]
sampled='--sampled' in sys.argv
for d in sorted(root.iterdir()):
 if not d.is_dir() or not (d/'session.txt').exists():continue
 s=(d/'session.txt').read_text();f=json.loads((d/'fixture.json').read_text());mem=[]
 for b in s.split('> ram\n')[1:]:
  a=[]
  for line in b.splitlines():
   m=re.match('([89a-f]0): ((?:[0-9a-f]{2}  ?){15}[0-9a-f]{2})',line)
   if m:a+=list(bytes.fromhex(m[2]))
  assert len(a)==128,(d,len(a));mem.append(a[:120])
 assert mem[0]==f['initial'],d
 def vals(cmd):return [int(re.search(r'#(\d+)',x.split('\n> ')[0])[1]) for x in s.split('> '+cmd+'\n')[1:]]
 scan=vals('print _scanEnd')[0];sw=vals('print *$0280');fire=vals('print *$000c')
 exp_sw=255-sum({'UP':16,'DOWN':32,'LEFT':64,'RIGHT':128}.get(k,0) for k in f['buttons'])
 assert all(v==exp_sw for v in sw) and all(bool(v&128)==('FIRE' not in f['buttons']) for v in fire)
 if sampled:
  assert len(sw)==len(fire)==2 and vals('print pc')==[0xf02c,0xf152] and vals('print _bank')[1]==2,(d,sw,fire,vals('print pc'))
 assert scan==(263 if d.name=='W012-B' else 262),(d,scan)
 diff=None
 if d.name in expected:
  diff={hex(i+128):[a,b] for i,(a,b) in enumerate(zip(mem[-1],expected[d.name]['after'])) if a!=b};assert not diff,(d,diff)
 res.append(dict(id=d.name,version=s.splitlines()[0],initial120=True,raster=scan,swcha=sw,inpt4=fire,sampled_bank=vals('print _bank')[1] if sampled else None,post120_diff=diff,rom_sha=f['sha256']))
print(json.dumps(res,indent=2))
