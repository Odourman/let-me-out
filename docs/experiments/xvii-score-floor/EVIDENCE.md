# XVII SCORE FLOOR evidence — developer observed

Tested commit 9074f9e81d8625890ae10ee78f0d5ce0baca6c7e; exact frozen RC1 base b706c9bc28843dd4cf65f2ee73831c07b9f1c3c4. DEVELOPER_PASS_WITH_LIMITATIONS, playable trial, STOP → MAIN XIX. No RC2/promotion/merge/release/independent verdict.

- [XVII permanent Drive folder](https://drive.google.com/drive/folders/1E3YQ04JLySbkbSpK83qO5xvigb8rYbFM).
- [ROM](https://drive.google.com/file/d/1Xm_oarYnEUsA9acck_vg8YWiSDaW2a9t/view),16384 bytes SHA256 `0f9a522ae3d6afbd1b65cf41cf29e395a7a3c165777fcd1285ce711c8eedfd23`.
- [Complete evidence ZIP](https://drive.google.com/file/d/1CxOmjAnnfTqtd9TiN8uF34BUaFguWdqN/view),21340452 bytes SHA256 `1c453fcee9f178c4b9e91a05ce0a615424262206fb5b6a256737a8833d2fbda6`. 2898 manifest payloads + manifest, all CRC and SHA verified. Source snapshot, builds, replay instructions, model, tests, raw native score/pixel/timing/stack/register logs, before/after screenshots, two native AV ZIPs, known limitations. Raw ZIP stored in project Drive rather than duplicated in Git.
- [Report](https://drive.google.com/file/d/1qGpV_mhrHl9e4d3ScVbWj4QP7yAIH7OC/view) SHA256 `dbac35a0c64bbaeb13c82eae212cb8883801b6fcf0c89942f4a03c7da234557b`.
- [Candidate gameplay](https://drive.google.com/file/d/1yw4udzOOUbTCjNsIhLg9irIMn3ILa9tb/view) SHA256 `d223d9555aae8c43c819a6b66930ea6ad09f53f748c0f68089cc72aae6354bdf`.
- [Exact RC1 control gameplay](https://drive.google.com/file/d/1oiyiRe4Mp5KW-QSWdcnrX4a1lLq8siZY/view) SHA256 `7d1dc1163a7e42df013de2728672736d7606e69a58dbba832924fc83f5615ae4`.
- [Actual native RGB comparison](https://drive.google.com/file/d/1GpfdqxGLkYhpciJxJsDORa127_HsnmYd/view) SHA256 `f66964f58db988180d9cbb27cbb153e9080fdab61861c89b2da00b70af0adaf3`.
- [Exact source overlay](https://drive.google.com/file/d/1d8r8tYwft9Ov3DzSdM69SwwkDt1UbjFP/view) SHA256 `eb5a0fa1f24f83555baf93ceb4d9502897e68b729c4c807562e5799b941058eb`.
- [Actions run49110171375](https://github.com/Odourman/let-me-out/actions/runs/49110171375), both jobs SUCCESS. All seven Drive metadata SHA/parent checked.

Actual SMOKE_PASS, 2136 event/control rows +1810 HUD checks,32 menu checks,853 timing rows all262/cache same,2194 protected graphics checks,4204 cold replay protected state match and TIA frame register rows identical. PCM not byte-identical; measured pickup write phase73 CPU cycles earlier in a matched prepared predecessor, tone values identical; no audio source changes. No new universal timer/stack or human/hardware proof. See full report.