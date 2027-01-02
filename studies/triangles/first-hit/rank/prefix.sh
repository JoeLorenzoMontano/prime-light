#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B prefix.py "$tmp/rows" | cmp prefix-counts.txt -
g++ -O3 -std=c++17 -fopenmp prefix.cpp -o "$tmp/sweep"
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-6}
for g in abc ab c; do
    "$tmp/sweep" "$g" 99999 < "$tmp/rows"
done | cmp prefix-tests.txt -
echo 'Observed rank fractions and shuffled comparisons matched'
