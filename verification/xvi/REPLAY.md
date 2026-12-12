# Reproduction

Linux x86_64, Python 3.12 with Pillow and numpy. Verify archive with sha256sum -c SHA256SUMS. For a fresh run extract into a directory named evidence with a writable parent. Place original inputs in its parent as indicated below. The independent stock Gopher v0.57.2 executable is gopher2600_linux_amd64 from https://github.com/JetSetIlly/Gopher2600/releases/tag/v0.57.2. Mark executable. The shared V1 kit tar SHA256 is ae8b407a53457589d302ed493bcbf1e5bcadb5631d758c9396be9ca2331561c3. Use the original kit and helper in https://drive.google.com/drive/folders/1Kk5e-WePyS9Abz8On0nRBGpcWVuBvh4F or recover the identical tar via the workflow.

| Parent path | Original input |
| --- | --- |
| dev | https://drive.google.com/file/d/1FjYjOFLzsr4k7bITLVjv-2M47Rz1SFaB/view |
| prior | https://drive.google.com/file/d/1WzQC8DaXNHSBo_DRcbTr7bd8MsBw4M34/view |
| base | https://drive.google.com/file/d/10igKR4tx9d08p6qxS96KKOG_N2fKF-iV/view |
| hud | https://drive.google.com/file/d/1NhmzkWntsvmh1tntaAwXa6QskZU0RlFo/view |
| death | https://drive.google.com/file/d/1LY5jeUJax4EZ7pyBIZStOPhfl0wU_IR8/view |
| room.zip | https://drive.google.com/file/d/1QcLLjRs-EWqpLJdJVwzc5QJBZswgo1aa/view |
| raw0.zip and raw1.zip | Optional for stresscheck.py. Run 49011949080 artifacts 16635751145 and 16635432015, SHA256 d698194f120fbe5fe110b577dddbcfe8347cacf974cd035d8c0f45eaba94904f and 04d68ba56d5134a454e83bf1a106f23cc272e208b72a5ccd6d237a67e96a8fb6. The extracted controller prefixes and tail evidence are included. |

From the extracted evidence directory with ../kit and ../gopher2600 ready:

    unzip -q ../dev -d ../D
    unzip -q ../prior -d ../P
    git clone https://github.com/Odourman/let-me-out.git ../src
    git -C ../src checkout --detach b706c9bc28843dd4cf65f2ee73831c07b9f1c3c4
    bash rerun.sh ../src ../kit ../gopher2600

The combined launcher was syntax checked. Its constituent probes were run individually or in batches. Inspect per-probe logs and counts even when a batch exits successfully. Paths, timestamps and execution order of shards may vary. Use a disposable checkout for generated assembler files. No product patch required. For data-only review run verify.py, extra_checks.py and pcm.py in the extracted directory with originals above. The original controller actions are from the observation rows of the developer HUD AV artifact natural.log, preserved in av/1 and pads.json. Both custom observer and stock runs execute these as fixed inputs. The prior manifest pins the reused test corpus. The prior cold 4204 action list in tests is not the selected stimulus.

CI workflow ci.yml is the exact isolated .github/workflows/verify-xvi.yml at 66b8b8a1b869f6ba3db3880ae3bc3d8d86a3289d. Re-run GitHub Actions 49020993210 for independent upstream observer capture, V1 X11 smoke and stock Stella. GitHub artifacts smoke.zip and pcm.zip included with sessions and raw signed little-endian 16-bit mono audio. The project observer adds a mixer/trigger and flushes frame audio before render. See its captured patch, commit and pinned rom/fullgame/lmoheadless.go.txt. Local Gopher uses unmodified stock. Use pcm.py to check all 4204 observations per ROM and sampled RGBs against stock, plus prior raw PCM. No substituted soundtrack.
