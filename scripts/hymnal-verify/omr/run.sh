#!/bin/bash
# args: image paths; skip those already exported
todo=()
for f in "$@"; do b=$(basename "$f"); b="${b%.*}"; [ -e "$HOME/hymnal-verify-work/omr/out/$b.mxl" ] || [ -e "$HOME/hymnal-verify-work/omr/out/$b.fail" ] || todo+=("$f"); done
[ ${#todo[@]} -eq 0 ] && exit 0
timeout 1200 flatpak run --filesystem=home org.audiveris.audiveris -batch -export -output "$HOME/hymnal-verify-work/omr/out" "${todo[@]}" >/dev/null 2>&1
for f in "${todo[@]}"; do b=$(basename "$f"); b="${b%.*}"; [ -e "$HOME/hymnal-verify-work/omr/out/$b.mxl" ] || touch "$HOME/hymnal-verify-work/omr/out/$b.fail"; done
