# Independent XVI-HUD verification

Read REPORT.md and REPLAY.md. From this directory run

    cat XVI.zip.part-* > XVI_VERIFICATION_II.zip
    sha256sum XVI_VERIFICATION_II.zip
    unzip XVI_VERIFICATION_II.zip -d evidence
    cd evidence && sha256sum -c SHA256SUMS

Expected archive digest

6dad5ebd807e0112529b82f85478579f6b0babb11e90d6f206aed43b57454882  XVI_VERIFICATION_II.zip
