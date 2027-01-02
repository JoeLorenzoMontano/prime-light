#!/bin/bash
# Run from any directory. All compiler and search outputs go to a temporary folder.
set -euo pipefail
cd "$(dirname "$0")/.."
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}
export LC_ALL=C
export PYTHONDONTWRITEBYTECODE=1
case "${1:-check}" in
  check)
    cmp minima.txt fives/revised/base.txt
    python3 fives/seven.py
    python3 fives/compare.py
    python3 fives/verify14.py
    python3 fives/counts.py
    python3 fives/filter_audit.py
    python3 audit.py
    sh fives/test_filter.sh
    g++ -std=c++17 -O3 verify.cpp -o "$tmp/verify"
    "$tmp/verify" < minima.txt
    "$tmp/verify" --fresh < fives/revised/fresh.txt
    ;;
  search|archive)
    name=minimum.cpp
    base=fives/revised/base.txt
    fresh=fives/revised/fresh.txt
    if [[ $1 == archive ]]; then
        name=fives/minimum.original.cpp
        base=fives/archived.txt
        fresh=fives/fresh.txt
    fi
    g++ -std=c++17 -O3 scales.cpp -o "$tmp/first"
    "$tmp/first" < ../../../scales.js
    python3 seeds.py < ../../../scales.js > "$tmp/s10"
    g++ -std=c++17 -O3 fives/seed.cpp -o "$tmp/seeds"
    "$tmp/seeds" > "$tmp/s50"
    g++ -std=c++17 -O3 -fopenmp "$name" -o "$tmp/search"
    "$tmp/search" < "$tmp/s10" | sort -n > "$tmp/r10"
    "$tmp/search" < "$tmp/s50" | sort -n > "$tmp/r50"
    cmp "$base" "$tmp/r10"
    cmp "$fresh" "$tmp/r50"
    ;;
  boxes)
    g++ -std=c++17 -O3 fives/check_radius.cpp -o "$tmp/radius"
    python3 fives/crosscheck.py "$tmp/radius" --jobs "$OMP_NUM_THREADS"
    python3 fives/seven.py
    ;;
  counts)
    tail -n +2 fives/expected.csv | cut -d, -f1-3 | tr ',' ' ' > "$tmp/steps"
    for depth in 10 14; do
       g++ -std=c++17 -O3 -fopenmp "fives/count$depth.cpp" -o "$tmp/counter"
       "$tmp/counter" < "$tmp/steps" | sort -k1,1n -k2,2n -k3,3n > "$tmp/hits$depth"
    done
    cmp "$tmp/hits10" fives/all10.txt
    cmp "$tmp/hits14" fives/third.txt
    python3 fives/counts.py
    ;;
  model)
    python3 fives/intensity.py
    python3 fives/future.py
    ;;
  *) echo 'Use check, search, archive, boxes, counts or model.' >&2; exit 2 ;;
esac
echo "PASS ${1:-check}"
