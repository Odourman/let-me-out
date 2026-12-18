#!/usr/bin/env bash
# Builds from an exact published source tree. Only shared script's expected SHA is replaced in a temporary copy.
set -euo pipefail
src="$(realpath "${1:?source tree}")"
out="$(realpath -m "${2:?fresh output directory}")"
dasm="$(realpath "${3:?approved dasm}")"
cd "$src/rom/fullgame"
expect=eeefca1f2d32b50b23faf1b871b36e1d825252b604dfc77cb95ca0af18110aeb
scratch=$(mktemp "$PWD/.build-orange.XXXXXX")
trap 'rm -f -- "$scratch"' EXIT
sed "s/7d45d940beeb82cf45752e15d208cedf6967d744ecf5bf1666f22710605516ed/$expect/" build_classic_expert.sh > "$scratch"
bash "$scratch" "$out" "$dasm"
test "$(wc -c < "$out/let-me-out.bin")" = 16384
printf '%s  %s\n' "$expect" "$out/let-me-out.bin" | sha256sum -c
