#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(realpath "$1")
sed -e 's/t.j0!=19/t.j0!=21/' -e 's/t.R10!=252000/t.R10!=336000/' ../isolation/pool.cpp > "$work/scan.cpp"
cp ../isolation/pool.inc "$work/"
# The norm square root is at most 50 R + 6 sqrt(3) S < 39 million.
sed -e 's/1900000/4200000/g' -e 's/18000000/41000000/g' ../isolation/near.inc > "$work/near.inc"
grep -q '42000000ULL' "$work/near.inc"
grep -q 't.R10!=336000' "$work/scan.cpp"
g++ -std=c++17 -O3 -fopenmp -DENDPOINT "$work/scan.cpp" -o "$work/scan"
python3 ../probe/check_subset.py | sed -e 's/assert(j==18/assert(j==21/' -e 's/1048576/4194304/g;s/252000/336000/g;s/p<=100000/p<=130000/g' > "$work/direct.cpp"
g++ -std=c++17 -O3 "$work/direct.cpp" -o "$work/direct"
