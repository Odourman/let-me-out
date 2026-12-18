#!/usr/bin/env bash
# Exact NTSC F6 MAIN XXIII development candidate. Use approved DASM (or pass it explicitly).
set -euo pipefail
out=$(realpath -m "${1:?usage: build_classic_expert.sh OUTPUT_DIR [DASM]}")
dasm=$(realpath "${2:-$(command -v dasm)}")
cd "$(dirname "$0")"
export LMO_B_GEOMETRY=1 LMO_F43=1 LMO_F46=1 LMO_NPC_COUNT=4 LMO_ANIMATION_POLISH=1 LMO_CURVE_AUDIO=1 LMO_AVHUD=1 LMO_AVSOUND=0 LMO_XV=5 LMO_EMERGENCY=1 LMO_SCOREFLOOR=1 LMO_P15=1 LMO_B10=1 LMO_MODE_XXIII=1 PYTHONDONTWRITEBYTECODE=1
python3 build_finish.py --polish --new-gait --aggression 5 --fast-box --animation-polish --curve-audio --music-v4 --fair-key --dual-priority --fast-touch --event-priority --d3-planner --f-edge --f-horizontal --f-ai --f-four --f-miss --f-tail --f-yellow --f43 --f43-ddr --f44 2 --f45 --f46 1 --f461 --f462 --f463 --f464 --f465 --f466 3 --f47 --irp 6 --bz 4 --xv 5 --dasm "$dasm" --out "$out"
printf '7d45d940beeb82cf45752e15d208cedf6967d744ecf5bf1666f22710605516ed  %s/let-me-out.bin\n' "$out" | sha256sum -c
