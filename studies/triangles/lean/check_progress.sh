#!/bin/bash
# Lean 4.19. Run with bash. Use --quick to skip the witness data.
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export LEAN_PATH="$work"
export LEAN_NUM_THREADS=1
parallelism=$(printenv JOBS || echo 4)
case "${1:-}" in
    --quick|"") ;;
    *) echo "Usage: bash check_progress.sh [--quick]" >&2; exit 2 ;;
esac
lean --version
for mod in Endpoint Recurrence Empty Deficit; do
    lean -j1 -DwarningAsError=true -o "$work/$mod.olean" "$PWD/$mod.lean"
done
lean -j1 -DwarningAsError=true -o "$work/Eighteen.olean" Eighteen.lean
lean -j1 -DwarningAsError=true -c "$work/Fast.c" -o "$work/Fast.olean" Fast.lean
leanc -O3 -fPIC -shared -DLEAN_EXPORTING -o "$work/Fast.so" "$work/Fast.c"
for mod in AllTen TenEndpoint Original TenData; do
    if [[ "$mod" == TenData && "${1:-}" == --quick ]]; then exit 0; fi
    lean -j1 -DwarningAsError=true --load-dynlib="$work/Fast.so" -o "$work/$mod.olean" "$PWD/$mod.lean"
done
printf '%s\n' E{0..5} L{0..5} RevisedTen | xargs -P "$parallelism" -I% bash -c 'lean -j1 -DwarningAsError=true --load-dynlib="$LEAN_PATH/Fast.so" -o "$LEAN_PATH/%.olean" "$PWD/%.lean" && echo "% OK"'
lean -j1 -DwarningAsError=true --load-dynlib="$work/Fast.so" -o "$work/Extension.olean" "$PWD/Extension.lean"
lean -j1 -DwarningAsError=true "$PWD/Through250k.lean"
