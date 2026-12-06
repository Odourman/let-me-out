exec(open('closure_targeted.py').read().split('with Session(')[0])
with Session([str(root/'tools/gopher2600'),'HEADLESS',str(rom)],'HEALTH-audio-priority',session_limit=90) as s:
 s.receive(time.monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
 setup(s)
 def event(e,label):
  stop(s,0xfa90,2);s.command(f'CPU SET A 0x{e:02x}');return runframe(s,label)
 r=event(2,'pickup-cue');assert r['ram'][95]==44
 r=event(0,'shot-rejected-during-cue');assert r['ram'][95]==44 and r['audio'][0]==[12,14,6]
 r=event(5,'death-preempts-pickup');assert r['ram'][95]==92 and r['audio'][0]==[12,19,8]
 # StopAlarm actual routine, authentic audio call-frame return; diagnostic PC redirection.
 stop(s,0xfa90,2);s.command('CPU SET PC 0xf9f7');r=runframe(s,'alarm-cancel')
 assert r['ram'][95]==r['ram'][118]==r['audio'][1][2]==0
 r=runframe(s,'music-resumes');assert r['ram'][118]==1 and r['audio'][1][2]==1
 poke(s,{0xac:0,0xb3:2,0xdf:0});runframe(s,'gameover-ready')
 s.command('STICK LEFT FIRE');r=runframe(s,'gameover-fire-restart');s.command('STICK LEFT NOFIRE')
 assert r['ram'][44]==3 and r['ram'][51]==0
result=dict(rows=rows,sp_min=low,hits=hits,classification='Diagnostic A/PC changes at real audio call, not controller-only natural history')
(out/'audio-priority.json').write_text(json.dumps(result,indent=2));print(json.dumps(dict(frames=len(rows),sp_min=low,pass_all=True)))
