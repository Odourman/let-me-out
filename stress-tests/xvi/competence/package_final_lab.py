import zipfile,hashlib,json,pathlib
P=pathlib.Path('/mnt/data');lab=P/'xvi-final-lab';cont=P/'xvi-cont'
def h(f):
 a=hashlib.sha256()
 with f.open('rb') as s:
  for b in iter(lambda:s.read(1024*1024),b''):a.update(b)
 return a.hexdigest()
def pack(name,files):
 d={str(f.relative_to(P)):f for f in files if f.is_file()};manifest=[dict(path=k,bytes=f.stat().st_size,sha256=h(f)) for k,f in sorted(d.items())];z=P/name
 with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as w:
  for k,f in d.items():w.write(f,k)
  w.writestr('MANIFEST.json',json.dumps(manifest,indent=2))
 with zipfile.ZipFile(z) as w:
  assert w.testzip() is None
  for r in manifest:
   assert hashlib.sha256(w.read(r['path'])).hexdigest()==r['sha256']
 r=dict(name=z.name,bytes=z.stat().st_size,sha256=h(z),manifest_entries=len(manifest));print(r,flush=True);return r
base=[f for d in lab.glob('D-*') if d.is_dir() for f in d.rglob('*') if f.is_file()]
audio=[f for d in lab.glob('audio-casual-*') if d.is_dir() for f in d.rglob('*') if f.is_file()];scripts=list(lab.glob('*.py'));meta=list(lab.glob('*.json'))+list(lab.glob('*.log'))
x=pack('XVI-room-D-neutral-and-hunt-evidence.zip',base+scripts+meta+audio)
y=pack('XVI-room-D-native-video-and-new-profiles.zip',[f for d in [cont/'D-video-replay',cont/'long-profile-pilot'] for f in d.rglob('*') if f.is_file()]+scripts+meta)
(P/'xvi-final-lab'/'package-index.json').write_text(json.dumps([x,y],indent=2))
