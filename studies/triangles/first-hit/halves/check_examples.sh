#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"/../../lean
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export LEAN_PATH="$work" LEAN_NUM_THREADS=1
flags=(-j1 -DwarningAsError=true)
lean "${flags[@]}" HalfSwap.lean | cmp records/halfswap.txt -
lean "${flags[@]}" BlockBalance.lean | cmp records/blockbalance.txt -
lean "${flags[@]}" -o "$work/Eighteen.olean" Eighteen.lean
lean "${flags[@]}" -c "$work/Fast.c" -o "$work/Fast.olean" Fast.lean
leanc -O3 -fPIC -shared -DLEAN_EXPORTING -o "$work/Fast.so" "$work/Fast.c"
lean "${flags[@]}" --load-dynlib="$work/Fast.so" -o "$work/AllTen.olean" AllTen.lean
lean "${flags[@]}" --load-dynlib="$work/Fast.so" SignExample.lean | cmp records/signexample.txt -
echo 'Both rows and the two swap calculations passed.'
