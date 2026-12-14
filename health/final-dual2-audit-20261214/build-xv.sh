#!/bin/bash
set -eu
ROOT=$(cd "$(dirname "$0")" && pwd)
cd "$ROOT/src/rom/fullgame"
python build_finish.py --polish --new-gait --aggression 5 --fast-box --animation-polish --curve-audio --music-v4 --fair-key --dual-priority --fast-touch --event-priority --d3-planner --f-edge --f-horizontal --f-ai --f-four --f-miss --f-tail --f-yellow --f43 --f43-ddr --f44 2 --f45 --f46 1 --f461 --f462 --f463 --f464 --f465 --f466 3 --f47 --irp 6 --bz 4 --xv "$1" --dasm "$ROOT/kit/kit/bin/dasm" --out "$ROOT/build-${2:-$1}"
