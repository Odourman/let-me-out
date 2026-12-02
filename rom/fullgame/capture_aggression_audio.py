import json,sys,hashlib,subprocess,os,pathlib
root=pathlib.Path('/tmp/lmo-compare'); label=sys.argv[1]; rom=pathlib.Path(sys.argv[2]).resolve();log=root/f'{label}.log';d=root/f'{label}-audio';d.mkdir(exist_ok=True)
fr=0;events=[]
for line in log.open():
 if not line.startswith('{'):continue
 r=json.loads(line)
 if r.get('event')!='tx':continue
 c=bytes.fromhex(r['hex']).decode().rstrip('\x04')
 if c=='STEP FRAME':fr+=1
 if c.startswith('STICK LEFT '):
  e=c.split()[-1];v=not e.startswith('NO');ev=(e if v else e[2:]).title();events.append(f'Left, {ev}, {str(v).lower()}, {fr}, 0, -68, -')
pb=d/'input.playback';pb.write_text('gopher2600playback\n1.2\n'+str(rom)+'\n'+hashlib.sha1(rom.read_bytes()).hexdigest()+'\nNTSC\n'+'\n'.join(events)+f'\nPanel, PanelPowerOff, , {fr}, 0, -68, -\n')
env=dict(os.environ,DISPLAY=':102',SDL_AUDIODRIVER='dummy',LD_PRELOAD='/tmp/lmo-p10/host/sdlshim.so',HOME=str(d),XDG_CONFIG_HOME=str(d),XDG_DATA_HOME=str(d),XDG_CACHE_HOME=str(d))
with (d/'audio.log').open('wb') as f:
 p=subprocess.run(['/tmp/lmo-tools/gopher2600','RUN','-wav','-tv','NTSC','-fpscap=false','-playbackIgnoreDigest',str(pb)],cwd=d,env=env,stdout=f,stderr=subprocess.STDOUT,timeout=150)
print(label,p.returncode,fr)
