#!/usr/bin/env python3
"""Independent audit of raw direct-emulator output; fails closed and records negative rows."""
import sys,json,hashlib,collections
from pathlib import Path
assert len(sys.argv)==3,"usage: audit_stream.py raw.jsonl audit.json"
path=Path(sys.argv[1]);out=Path(sys.argv[2])
hashes=hashlib.sha256();active=0;n=0;bad=[];hist=collections.Counter();rooms=collections.Counter()
profiles=collections.Counter();key=collections.Counter();events=collections.Counter();minsp=255
last=None
with path.open() as f:
 for line in f:
  hashes.update(line.encode());r=json.loads(line);n+=1
  if r["frame"]!=n:bad.append([n,"noncontiguous frame number"])
  total=r["scanlines"];hist[total]+=1
  if n>1 and total!=262:bad.append([n,"raster",total])
  if r["failure"]:bad.append([n,"runtime",r["failure"]])
  if r["active"]:
   active+=1; q=r["ram"];rooms[q[58]]+=1;key[q[47]&127]+=1
   if q[58] not in range(4):bad.append([n,"room",q[58]])
   if q[46] not in range(4):bad.append([n,"carrier",q[46]])
   if (q[47]&127)>2:bad.append([n,"keystate",q[47]])
  d,fire,reset=r["input"]
  if d not in range(9):bad.append([n,"invalid_direction",d])
  if r["pins"][0]&240 != 240-[0,16,32,64,128,80,144,96,160][d]:
   bad.append([n,"port pin mismatch",r["pins"][0],d])
  if bool(r["pins"][1]&128)==bool(fire):bad.append([n,"fire pin mismatch"])
  if bool(r["pins"][2]&1)==bool(reset):bad.append([n,"reset pin mismatch"])
  minsp=min(minsp,r["sp_min_to_date"])
  if minsp<0xf7:bad.append([n,"stack underflow",minsp])
  if last is not None:
   a,b=last["ram"],r["ram"]
   if a[4]==0 and b[4]!=0:events["shot_0_to_1"]+=1
   if a[44]>b[44]:events["deaths"]+=1
   if a[51]==0 and b[51]==1:events["exits"]+=1
   if a[47]&127==1 and b[47]&127==2:events["key_pickup"]+=1
  last=r
result=dict(records=n,active=active,raw_sha256=hashes.hexdigest(),
 scanline_histogram=dict(hist),active_room_histogram=dict(rooms),active_key_histogram=dict(key),
 min_stack_pointer=minsp,max_observed_stack_bytes=255-minsp,events=dict(events),
 anomalies=bad[:100],anomaly_count=len(bad))
out.write_text(json.dumps(result,indent=2))
print(json.dumps(result))
assert not bad,"independent natural stream audit failed"
