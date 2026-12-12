# XVI evidence (developer observations)

Tested source b706c9bc28843dd4cf65f2ee73831c07b9f1c3c4, exact frozen B-only base 03f305646026399a9de536a0dcb3a637f083670c. HUD-only DEVELOPER_PASS_WITH_LIMITATIONS, death pitch optional user audition, shot overlay and combined REJECTED due to proven projectile-cadence regression. No promotion or independent verdict.

- [Complete evidence ZIP](https://drive.google.com/file/d/1FjYjOFLzsr4k7bITLVjv-2M47Rz1SFaB/view), 25886729 bytes, SHA256 `fd28a6a601734242060025b0ea455661425bfd4c625774b4aad5e1c857eeca39`, 3126 manifest entries + manifest, all CRC and SHA verified. Includes all five native AV archives, negative ROMs, raw probes, scripts, reproducible source snapshot, input witnesses and before/after images. Full raw evidence retained on official Drive, linked rather than duplicating large Git archive.
- [Report](https://drive.google.com/file/d/1qc33ZaVzofWGN0dBrUHEgdxEN4fCVrOG/view) SHA256 `0ef90bbe14da1a57c049faaf317a5d9d519a0bcb13c3b2293532dfd29a7147a5`.
- [HUD ROM](https://drive.google.com/file/d/1NhmzkWntsvmh1tntaAwXa6QskZU0RlFo/view) SHA256 `e22b375c3a0b8d3776c94f080436dc1a918cefdf077988df405fd47a5fea5390`.
- [Death audition ROM](https://drive.google.com/file/d/1LY5jeUJax4EZ7pyBIZStOPhfl0wU_IR8/view) SHA256 `204861e660d8c771157135e229ea395ffe89da7c1ef2aa23f397a5cbf9691248`.
- [HUD gameplay](https://drive.google.com/file/d/1xeiw3cp34pdPqPV7ajEd4YeENRBaoW2x/view) SHA256 `7d1dc1163a7e42df013de2728672736d7606e69a58dbba832924fc83f5615ae4`.
- [Death audition gameplay](https://drive.google.com/file/d/113fKxTgrms-2KmZJK30lKVQ8_RBkY46_/view) SHA256 `46565c7ae0e86975d4116eafb9ca121fb50631200310d21317fc9acda9b11705`.
- [Exact matched control gameplay](https://drive.google.com/file/d/15jvFD13SgsOecm5KvRvS3kifNHCAt6p2/view) SHA256 `64edeae4f6a66e43571cd30a2049e2b375370827c546b9eaa9e1e4260ec386b7`.
- [READY comparison](https://drive.google.com/file/d/1Wwkf9uaKkUOEoLVNPMd07tO2Sh-7cey9/view) SHA256 `1b661aa18651bdab3e470a688a9bef00cd9a9bf9d7baf387fec5e4c1cfb98726`.
- [Game Over comparison](https://drive.google.com/file/d/1IjqwtSyvOKWSfWOwcBX60vCrsSBHjevA/view) SHA256 `45e47944f3aaf5193a10fd8e54d29612ec08d0679e1b9acf08088fd1733e3e26`.
- [Original death PCM excerpt](https://drive.google.com/file/d/1secyXsJhx35H8vl7ubvGjgnPOPixHV9E/view) SHA256 `0f23d17bca95a08ea4422a5a8273f5b06b9c5790967a4ed9a85905986387aa28`.
- [Experimental death PCM excerpt](https://drive.google.com/file/d/1aCJ1SXAPJSTiaFGso5vGhUa1QXFWIQfc/view) SHA256 `b2e1641346bdd8f72e7165f2db4515f9eef85e0d47c649afaa9605be1a3e486d`.
- [Exact source overlay](https://drive.google.com/file/d/1exqFAdjbiBu6cxYBU7PyUTMG9gok95_-/view) SHA256 `50a25a281fd7fe27404e874d7856c95aa5f1f6eca354557fce3919305c4928fd`.
- [Actions run 48987333448](https://github.com/Odourman/let-me-out/actions/runs/48987333448) all five jobs SUCCESS. Success is artifact/build/replay success, not acceptance of shot variants. All twelve Drive metadata SHA/parent checked.

Critical negative: actual cold replay first projectile Y difference at 2668 (93 vs 92), same hit one frame late at 2679 instead of2678. Stock debugger $F338 LDA INTIM reads25 versus24 at2668 and2674, threshold25 controls third substep. Keep original projectile rule. No further creative adoption, no production, merge, PAL, mapper, G5 closure, release or independent self-verdict.
