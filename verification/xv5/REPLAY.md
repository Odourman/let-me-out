# Reproduction

Linux x86_64, Python 3.12 with numpy, Pillow, DejaVu Sans, native DASM in the project kit. No installation in the game repository. Review scripts before use. For raw-data recalculation run python finalchecks.py and python compare.py in the extracted archive. For python audit.py place the two original Drive ZIPs next to the extracted folder under names x and b.

- x https://drive.google.com/file/d/1Iauh3fJCZr5pbo2mU_GNKr83LWouDql6/view
- b https://drive.google.com/file/d/1k9ecAwdwWAhjUvTIu4wxZt9xyK5vspTm/view
- kit https://drive.google.com/file/d/1ynafxW-TcJlP6iwzGXKZRqyXzIQ43mb7/view (ZIP SHA256 b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b). Unzip and untar. Use helper included here on X11 host or consult the archived isolated CI workflow and its pinned kit parts.

Use a separate fresh directory for execution. Starting inside extracted package with ../kit, ../x and ../b present and no existing targets:

    git clone https://github.com/Odourman/let-me-out.git ../repo
    git -C ../repo checkout --detach 03f305646026399a9de536a0dcb3a637f083670c
    git -C ../repo worktree add --detach ../bz aa01fe7ca35628b2efedca2daa8ed2aa91c2c28e
    mkdir -p ../fresh/extended ../fresh/pinned
    cp -r tests input prev build-ir *.py *.sh ../fresh/
    cp -r extended/tests ../fresh/extended/
    cd ../fresh
    curl -fL https://github.com/JetSetIlly/Gopher2600/releases/download/v0.57.2/gopher2600_linux_amd64 -o pinned/gopher2600
    chmod +x pinned/gopher2600
    bash atari2600-x11-bootstrap.sh ../kit smoke-new
    bash replay.sh
    python finalchecks.py

Run replay on a host supporting the X11 backend or split smoke to Actions as in this campaign. The helper does not substitute for the separate 0.57.2 checks. Archive build-ir sourced from BZ4 independent evidence ZIP assembled in part order under verification/bz4-independent-20261208 at c6e1723345820957c28282e4323341444b045568. All other builds fresh. Combined replay.sh assembled from executed commands, syntax checked, not itself rerun from an empty directory. Per-probe commands executed separately. Absolute test locations are relocated by replay.sh. No product modifications. Generated paths and timestamps will vary. Use measured values, hashes of ROMs and event identities for comparisons.

Raw logs include unsuccessful attempts. geo.log and early score logs lacked paths, corrected by build-control link and previous HUD oracle. coldbz.log used XV decoder on BZ and was replaced by coldbzfix.log. deltabz and deltabz2 had wrong pending credit initialization, corrected from BZ4 listing in deltabz3. Phase script initially shadowed variant with offset causing 999880 filename, disregarded and rerun separately. timer0/1 replaced by boundary0/1. Only WaitBlank qualified in those logs. Use threshold.log and forced2/forcedB for the actual pre-shot CMP at F5CF. pre24 stops with zero exits, its 443-frame extraction is input only. bad-1.png records startup. Stack recorder ends with process cleanup after complete event. Do not count diagnostic retries as extra passes.

The game executable and product sources remain under their existing project terms. This is a verification bundle, not a release.
