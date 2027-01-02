#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(realpath "$1")
sed -e 's/t.j0!=19/t.j0!=20/' -e 's/t.R10!=252000/t.R10!=190000/' ../isolation/pool.cpp > "$work/scan.cpp"
cp ../isolation/pool.inc "$work/"
# The norm square root is at most 50 R + 6 sqrt(3) S < 21 million.
sed -e 's/1900000/2400000/g' -e 's/18000000/23000000/g' ../isolation/near.inc > "$work/near.inc"
grep -q '24000000ULL' "$work/near.inc"
grep -q 't.R10!=190000' "$work/scan.cpp"
g++ -std=c++17 -O3 -fopenmp -DENDPOINT "$work/scan.cpp" -o "$work/scan"
python3 ../probe/check_subset.py | sed -e 's/assert(j==18/assert(j==20/' -e 's/1048576/2097152/g' > "$work/direct.cpp"
g++ -std=c++17 -O3 "$work/direct.cpp" -o "$work/direct"
