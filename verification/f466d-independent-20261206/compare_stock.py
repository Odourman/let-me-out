#!/usr/bin/env python3
"""Independent verifier: replay direct-emulator joystick stream on untouched stock Gopher.
Compare actual controller pins, frame raster and gameplay-visible RIOT, never write ROM/RAM.
"""
import json,sys,re,hashlib,time
from pathlib import Path
assert len(sys.argv)==5,"usage: compare_stock.py ROM DIRECT_JSONL STOCK_BIN OUT"
rom=Path(sys.argv[1]); rows=Path(sys.argv[2]);binary=Path(sys.argv[3]);out=Path(sys.argv[4])
assert hashlib.sha256(rom.read_bytes()).hexdigest()=="c0e7e27c2ed8aacceac49d2e88a695027afb6ee0483f5e64ea76f31cfdf6a3b9"
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"rom/fullgame"))
from capture import Session
import capture
capture.record=lambda *_args,**_kwargs:None
direction={0:(),1:("UP",),2:("DOWN",),3:("LEFT",),4:("RIGHT",),5:("LEFT","UP"),6:("RIGHT","UP"),7:("LEFT","DOWN"),8:("RIGHT","DOWN")}
PUBLIC=[*range(9),*range(16,21),*range(22,26),*range(27,31),*range(32,36),*range(41,52),58,118]
def peek(s,addresses):
    values=[]
    for i in range(0,len(addresses),16):
        ans=s.command("PEEK "+" ".join(f"0x{x:04x}" for x in addresses[i:i+16]))
        values.extend(int(z,16) for z in re.findall(rb"= 0x([0-9a-f]+)",ans))
    assert len(values)==len(addresses),(len(values),len(addresses))
    return values
sample=[json.loads(line) for line in rows.open()][:240]
assert len(sample)>=200,"qualification did not run 200 full frames"
mismatch=[]
with Session([str(binary),"HEADLESS",str(rom)],"verification-stock-parity",session_limit=720) as s:
    s.receive(time.monotonic()+30)
    assert s.command("VERSION REVISION").decode().splitlines()[0]=="v0.57.2"
    assert s.command("CARTRIDGE MAPPER").decode().strip()=="F6"
    for r in sample:
        d,fire,reset=r["input"]
        for key in ("UP","DOWN","LEFT","RIGHT","FIRE"):s.command("STICK LEFT NO"+key)
        for key in direction[d]:s.command("STICK LEFT "+key)
        if fire:s.command("STICK LEFT FIRE")
        s.command("PANEL HOLD RESET" if reset else "PANEL RELEASE RESET")
        pin=peek(s,[0x280,0x0c,0x282])
        assert pin[0]&240==r["pins"][0]&240,(r["frame"],"SWCHA",pin,r["pins"])
        assert pin[1]&128==r["pins"][1]&128,(r["frame"],"INPT4",pin,r["pins"])
        assert pin[2]&1==r["pins"][2]&1,(r["frame"],"SWCHB",pin,r["pins"])
        s.command("STEP FRAME")
        raster=int(s.command("TV FRAME").decode().split("total: ")[-1])
        actual=peek(s,range(0x80,0xf8))
        delta={hex(j+0x80):(actual[j],r["ram"][j]) for j in PUBLIC if actual[j]!=r["ram"][j]}
        if delta or raster!=r["scanlines"]:
            mismatch.append({"frame":r["frame"],"pixels_raster":(raster,r["scanlines"]),"ram":delta})
            break
report={"rows":len(sample),"compared":sample[len(sample)-1]["frame"] if not mismatch else mismatch[0]["frame"],"mismatches":mismatch,
        "public_ram_fields":len(PUBLIC),"stock_version":"v0.57.2","rom_sha":hashlib.sha256(rom.read_bytes()).hexdigest()}
out.write_text(json.dumps(report,indent=2))
print(json.dumps(report))
assert not mismatch,"direct-vs-stock observer qualification FAIL"
