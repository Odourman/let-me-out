# XV5 independent evidence

From verification/xv5 on this branch run

    cat XV5.zip.part-* > XV5_VERIFICATION_II.zip
    echo '235ed9050ba785a2f9ec79f923711c69bd301bea2ff5b3958965ff04f694af3b  XV5_VERIFICATION_II.zip' | sha256sum -c
    unzip -q XV5_VERIFICATION_II.zip -d independent
    cd independent
    sha256sum -c SHA256SUMS

Read REPORT.md and REPLAY.md. The ci directory archives the official V1 kit split into parts and the two-session stock Stella probe for the isolated workflow.
