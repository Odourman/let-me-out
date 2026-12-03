# Final D3 independent HEALTH and AI 2.0 readiness

[Full report to MAIN XIII](reports/HEALTH_D3_TO_MAIN_XIII.md).

**Focused HEALTH passes in tested domains; no new confirmed ROM defect. No AI/renderer implementation or product promotion.**

[Evidence ZIP in official project Drive](https://drive.google.com/file/d/1nigOcdOcRIAPE2iDNRZDCgRaIfrW8pok/view): 102476419 bytes,233 entries, SHA-256 `cd2c13993266f693443a57681a3f35b0d02242f4c7b41ef4c99b89f61285fc88`, CRC PASS locally.

Exact source6469c02c604d77ff09b0239d576f8290ab097b97; D3 ROM SHA2563b537293cebb76bd9e1b0eb5abe578a5455e20673a978852786e4425d7e1ef32. Both new native builds match; D2 negative preserved and reproduced. Standard F6 NTSC16384.

Extract the ZIP into health-d3/ in a checkout of the exact source. The developer-D3.zip inside is archived developer evidence, not a new independent test. All other fresh logs and scripts are labeled by domain. Stock Gopher2600 v0.57.2 must be linked at the BIN location in rom/fullgame/capture.py; py65 1.2.0 is expected at /tmp/health-py65. Native DASM required for rebuilding.

```sh
python3 health-d3/tools/planner_equivalence.py health-d3/evidence/D2 health-d3/evidence/build1
python3 health-d3/tools/edge_equivalence.py health-d3/evidence/D2 health-d3/evidence/build1
python3 health-d3/tools/fixture_variants.py health-d3/evidence/build1/let-me-out.bin /ABS/OUT/witness
python3 health-d3/tools/refine_reachability.py
python3 health-d3/tools/factorized_readiness.py
python3 health-d3/tools/horizontal_applicability.py
```

The 1065-byte reclaim and458-byte factorized allocation are advisory analyses. No frozen ROM byte was removed or modified. Reachability refinement documents the required valid index domains, not corrupt-RAM behavior. Finite tests are not WCET; injected fixtures are not natural reachability. G5_FORMAL_OPEN; INDEPENDENT_VERIFICATION=NOT_RUN.

[Report copy on official Drive](https://drive.google.com/file/d/1Dx3t3eKP_w8pKNY1KoxmkfrVktdw8dzG/view). Report and complete ZIP were downloaded again: report byte-identical; ZIP size/SHA/233 entries/CRC match. See reports/DELIVERY_READBACK.json.
