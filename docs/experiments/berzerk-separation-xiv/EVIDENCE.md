# BZ XIV — evidence (developer only)

Exact tested source aa01fe7ca35628b2efedca2daa8ed2aa91c2c28e

- [ROM](https://drive.google.com/file/d/1kg-D7DUfkiFYuhTP6ZZHoREUSyvEFP7S/view) SHA256 `78043efbbcf4675b6d96a33639f30c2b155e0a048a795842ed0aaf1a032af3ff`
- [BZ4 native TIA gameplay](https://drive.google.com/file/d/1hTOjPIf1KvPNQZx3muwpgaqDstA3lIMF/view) SHA256 `dca17c72c9ee5a81569a22e43a1e1c4bd160683fd88acf3fb1a322983f904453`
- [IRP6 matched native TIA gameplay](https://drive.google.com/file/d/1gINdYe8nthm-_SWYGLfiq2GiKyZMRFrp/view) SHA256 `6d06a41fd4bf229df25350360101bc3cc90c51c1fe70af1dadf2ee7e6602231f`
- [Evidence ZIP](https://drive.google.com/file/d/1rFbTI-Gv_30Pn6J64-kZ2d-83_hTBO7t/view) 15341434 bytes, SHA256 `9b74788f88d329bb149dcfbf2e4b5ff7b69806cdbc1df0e9bc6874720a91a435`, 949 manifest entries plus manifest; CRC and SHA verified.
- [Report](https://drive.google.com/file/d/1by6I2wJZ3ZSWL6TQnL3Sv5oRXhEqsFKf/view) SHA256 `91d6a2b34af14a7791076b236053669dbac618b8a85f4aa919f76d320bc31e0e`
- [Source overlay](https://drive.google.com/file/d/12Aoda3Cvn1XyCQtoxEv3CwJGkf8sVBEL/view) SHA256 `f6bc462627e052dc082f22f2e3ae6da8c16750f3676805bd6c4d90212f3c66a1`
- [Matched AV workflow](https://github.com/Odourman/let-me-out/actions/runs/48141204244) both jobs success, native audio artifacts verified.

Reproduction erratum: dynamic stack script takes ROM and input log, e.g. `python tests/stack_replay.py build-4/let-me-out.bin tests/stack-cold-input.jsonl`, not a numeric variant. All five final Drive metadata checksums and parent match. IRP6 and C9 unchanged. No promotion, independent verdict, or release.
