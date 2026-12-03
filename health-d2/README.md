# Final D2 - renewed HEALTH audit

**HEALTH_D2_FAIL_DIRECTED_VBLANK; no flicker implementation or product promotion.**

[Full report to MAIN XIII](reports/HEALTH_D2_TO_MAIN_XIII.md).

[Evidence package on official project Drive](https://drive.google.com/file/d/1bJmNKpoY-7iGnlCL8R9AG3GSlfvpbNh7/view?usp=drivesdk): 91,823,217 bytes, 292 ZIP entries, SHA-256 `ce83f1e6776d4341294cc030a78235d11d0e8f5a457d2412edcf46d7a7a6d255`, ZIP CRC PASS locally.

Source remains c0dd2241a5589a8d79cd016963fa309b7666c96f; ROM remains 55ca3e615b7f21237c038da0dda990fe4b371c091e516d05bea957adb57c67e7. D1 preserved at b7bca289f3d2d53760a02693fd1d479eb24c4d0d.

Extract the package into `health-d2/` within a checkout of the exact source. New raw logs and build listings are under evidence/. Original downloaded developer ZIPs are explicitly archived inputs, not new independent runs. Script paths assume repository-root working directory. Stock Gopher2600 v0.57.2 must be linked at the BIN location documented in capture.py; native DASM and Python/py65 1.2.0 required.

Key reproductions:

```sh
python3 health-d2/tools/reproduce_budget_fixture.py health-d2/evidence/build1/let-me-out.bin /ABS/OUT/D2-fixture
python3 health-d2/tools/fixture_no_phase_breaks.py health-d2/evidence/build1/let-me-out.bin /ABS/OUT/D2-uninterrupted
python3 health-d2/tools/overlap_compare.py health-d2/evidence/D1/let-me-out.bin health-d2/evidence/build1/let-me-out.bin
python3 health-d2/tools/table_feasibility.py
```

The fixture's box legality is proven; natural reachability is not. The table generator is an offline advisory model and writes JSON only. No candidate renderer binary is built or patched.

G5_FORMAL_OPEN; INDEPENDENT_VERIFICATION=NOT_RUN.

[Report copy on official Drive](https://drive.google.com/file/d/1J11sOcrLBDv_Tz9v-Pw3LopaN5MzL80N/view). Report and ZIP were downloaded again: report byte-identical, ZIP SHA/size/292 entries/CRC match. See reports/DELIVERY_READBACK.json.
