"""Build a synthetic controller playback; PCM is a separate native replay."""
import hashlib
from pathlib import Path
rom=Path("build-audit/let-me-out.bin").resolve()
assert hashlib.sha256(rom.read_bytes()).hexdigest()=="34af246f12042807bc3ebc82d20a3e0a2751a081b12f0d242c1df6b70f5fc64b"
events=[(24,"Fire",True),(25,"Fire",False)]
for i in range(12):
    t=40+i*65
    d=("Right","Up","Left","Down")[i%4]
    events += [(t,d,True),(t+5,"Fire",True),(t+7,"Fire",False),(t+55,d,False)]
events.sort()
p=Path("audio-out");p.mkdir(exist_ok=True)
with (p/"synthetic.playback").open("w") as f:
    f.write("gopher2600playback\n1.2\n"+str(rom)+"\n"+hashlib.sha1(rom.read_bytes()).hexdigest()+"\nNTSC\n")
    for frame,key,state in events:
        f.write(f"Left, {key}, {str(state).lower()}, {frame}, 0, -68, -\n")
    f.write("Panel, PanelPowerOff, , 900, 0, -68, -\n")
