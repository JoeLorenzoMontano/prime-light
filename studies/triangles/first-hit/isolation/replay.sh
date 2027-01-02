#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 plan.py | cmp forecast.txt -
python3 score.py | cmp results.txt -
python3 late.py | cmp late_check.txt -
python3 chart.py | cmp errors.svg -
echo "Recorded results and nine late false starts checked."
if [[ ${1:-} == --quick ]]; then exit 0; fi
python3 plan.py jobs > "$work/jobs"
g++ -O3 -std=c++17 -fopenmp pool.cpp -o "$work/pool"
OMP_NUM_THREADS=${OMP_NUM_THREADS:-6} "$work/pool" < "$work/jobs" | sort -n | cmp starts.txt -
g++ -O3 -std=c++17 direct.cpp -o "$work/direct"
"$work/direct" < "$work/jobs" | cmp direct.txt -
g++ -O3 -std=c++17 -fopenmp -DENDPOINT pool.cpp -o "$work/near"
OMP_NUM_THREADS=${OMP_NUM_THREADS:-6} "$work/near" < "$work/jobs" > "$work/trace"
for file in counts.txt radii.txt; do cp "$file" "$work/original-$file"; done
# The score program writes tables in the working directory. Use a temporary copy.
ln -s "$PWD/starts.txt" "$work/starts.txt"
here=$PWD
(cd "$work" && python3 "$here/endpoint.py" trace) | cmp endpoint.txt -
for file in counts.txt radii.txt; do cmp "$work/original-$file" "$work/$file"; done
echo "Full enumeration, subset cross-check and endpoint scan matched."
