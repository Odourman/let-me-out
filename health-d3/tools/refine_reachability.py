"""Reproduce the conservative graph then apply explicit source-proven index domains."""
import runpy,json
from pathlib import Path
r=Path(__file__).resolve().parents[1];runpy.run_path(str(r/'tools/reachability.py'))
p=r/'evidence/reachability.json';d=json.loads(p.read_text())
domains={0xf057:(0,6,'SpawnDir seven anchors'),0xf098:(0,6,'SpawnDir seven anchors'),0xf04e:(0,6,'SpawnY seven anchors'),0xf08f:(0,6,'LaterSpawnY seven anchors'),0xf146:(0,3,'RoomNumber'),0xf049:(0,6,'SpawnX seven anchors'),0xf456:(0,31,'ColumnMask and31'),0xf08a:(0,6,'LaterSpawnX seven anchors'),0xf630:(0,31,'BoxMask and31'),0xfb8b:(128,255,'FinalModHigh sign-set X only'),0xf9cc:(0,60,'CurveOuter FrameClock'),0xfb87:(0,127,'FinalModLow nonnegative X only'),0xf9dd:(0,3,'CurveOuter two ROL bits'),0xf3a4:(0,15,'fixed 16-entry cardinal')}
for g in d['regions']:
 g['domain_refined_references']=[]
 for pc,mn,mode,a,end in g['conservative_data_references']:
  low,hi,why=domains[int(pc,16)];start=int(a,16)+low;stop=int(a,16)+hi;assert stop<int(g['start'],16) or start>=int(g['end_exclusive'],16)
  g['domain_refined_references'].append({'pc':pc,'index_range':[low,hi],'effective_addresses':[hex(start),hex(stop)],'proof':why})
 g['reclaimable_after_domain_checks']=not g['reached_code']
d['indirect_data_domain']='MapPtr F9..FC, offset0..109; full box bounds before tile lookup; FA71 follows 110-byte collision. Valid noncorrupt stack/RAM assumed.';d['candidate_reclaim_bytes']=sum(g['bytes'] for g in d['regions']);d['status']='source/listing proof in documented valid-state domains, no bytes removed';p.write_text(json.dumps(d,indent=2));print('domain-refined reclaim',d['candidate_reclaim_bytes'])
