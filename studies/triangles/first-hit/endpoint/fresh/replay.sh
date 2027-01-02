#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-8}
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 draw.py 18 > "$work/jobs"
echo "dd88c03ab971d3c86e04d01f9aeae5ac2dc6efb7ecfe88a509b8f2b99869518e  $work/jobs" | sha256sum -c -
python3 run.py | cmp results.txt -
echo "Job digest, final labels and primary test matched."
if [[ ${1:-} == --quick ]]; then exit 0; fi
if [[ -n ${FRESH_TRACE:-} ]]; then
    ln -s "$(realpath "$FRESH_TRACE")" "$work/trace"
else
    sed -e 's/t.j0!=19/t.j0!=18/' -e 's/t.R10!=252000/t.R10!=215519/' ../../isolation/pool.cpp > "$work/scan.cpp"
    g++ -I../../isolation -std=c++17 -O3 -fopenmp -DENDPOINT "$work/scan.cpp" -o "$work/scan"
    "$work/scan" < "$work/jobs" > "$work/trace"
fi
python3 run.py "$work/trace" | cmp late.txt -
(cd .. && python3 ../probe/check_subset.py) > "$work/direct.cpp"
g++ -std=c++17 -O3 "$work/direct.cpp" -o "$work/direct"
"$work/direct" < "$work/jobs" > "$work/direct-data"
python3 ../../probe/check_subset.py "$work/jobs" "$work/trace" "$work/direct-data" | cmp subset.txt -
echo "Extraction and independent enumeration matched."
