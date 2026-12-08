# BZ-4 independently verified evidence archive

This verifier-only archive preserves BZ-4 compared against frozen IRP-6 and does not modify any game code.

## Download
The original, unsegmented ZIP is in the official project Drive folder:
https://drive.google.com/file/d/1sVI7khn9oeR-6ueHdYXX97d-7kN8P_M6/view

The GitHub repository includes the same binary as eight ordered Git blobs split only to avoid GitHub transport limits. Reconstruct in any POSIX shell from this folder:

```sh
cat LET_ME_OUT_BZ4_VERIFICATION_II_INDEPENDENT_EVIDENCE.zip.part-0{1,2,3,4,5,6,7,8} > LET_ME_OUT_BZ4_VERIFICATION_II_INDEPENDENT_EVIDENCE.zip
sha256sum LET_ME_OUT_BZ4_VERIFICATION_II_INDEPENDENT_EVIDENCE.zip
# Expected: 98a2dba3b1d639325a20f6db0ad01c88471cb804c4f378a2398e4040e594f426
unzip -t LET_ME_OUT_BZ4_VERIFICATION_II_INDEPENDENT_EVIDENCE.zip
```

Total original ZIP: 6,748,000 bytes. Parts 01-07 are exactly 900,000 bytes each; part08 is 448,000 bytes. The ZIP contains 252 SHA-256 manifest entries plus manifest (253 ZIP entries); verified 252/252 manifest hashes and ZIP CRC. The independent scripts and raw emulator data are in the archive. Tests are marked independent versus raw developer reparse, synthetic, or incomplete. This is bounded technical verification, not hardware or human-test approval.

Frozen BZ-4: `aa01fe7ca35628b2efedca2daa8ed2aa91c2c28e`, ROM SHA-256 `78043efbbcf4675b6d96a33639f30c2b155e0a048a795842ed0aaf1a032af3ff`.
