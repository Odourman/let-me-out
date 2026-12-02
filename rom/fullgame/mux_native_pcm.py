"""Mux native TIA samples from same emulator execution, use measured frame boundaries."""
import csv,json,sys,hashlib,wave,subprocess
from pathlib import Path
r=Path(sys.argv[1]);frames=list(csv.DictReader((r/'tia.frames.csv').open()))
summary=next(json.loads(l) for l in (r/'video.log').open() if l.startswith('{') and json.loads(l).get('event')=='video_summary')
n=summary['frames'];assert len(frames)>=n,(len(frames),n)
# The capture is after each STEP FRAME. Check exact frame sequence and per-frame native sample count.
frames=frames[:n]
ids=[int(d['frame']) for d in frames];ends=[int(d['samples']) for d in frames]
assert all(b==a+1 for a,b in zip(ids,ids[1:])),ids[:12]
assert all(int(d['scanlines'])==262 for d in frames[1:]),summary
assert all(b-a==524 for a,b in zip(ends,ends[1:])),[b-a for a,b in zip(ends,ends[1:]) if b-a!=524][:20]
pcm=(r/'tia.s16le').read_bytes();assert len(pcm)>=ends[-1]*2
# Omit one cold-start irregular frame in both streams, no guessed offset.
start=ends[0];end=ends[-1];sr=31469
with wave.open(str(r/'tia-native.wav'),'wb') as w:w.setparams((1,2,sr,0,'NONE','not compressed'));w.writeframes(pcm[start*2:end*2])
assert any(pcm[start*2:end*2])
subprocess.run(['ffmpeg','-v','error','-y','-i',str(r/'video/gameplay-silent.mp4'),'-i',str(r/'tia-native.wav'),'-vf','trim=start_frame=1,setpts=PTS-STARTPTS','-c:v','libx264','-preset','veryfast','-crf','15','-c:a','aac','-b:a','128k','-shortest',str(r/'gameplay-native-tia.mp4')],check=True)
d=dict(frames=n-1,samples=end-start,rate=sr,first_frame=ids[1],last_frame=ids[-1],native_pcm_sha256=hashlib.sha256(pcm[start*2:end*2]).hexdigest(),capture='same execution Gopher2600 TIA mixer + per-frame flush, first irregular startup frame omitted')
(r/'av-identity.json').write_text(json.dumps(d,indent=2));print(json.dumps(d))
