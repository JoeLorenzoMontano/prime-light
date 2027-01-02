#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=${OMP_NUM_THREADS:-8}
python3 plan.py jobs > "$work/jobs"
python3 plan.py | cmp locked.txt -
test "$(sha256sum "$work/jobs" | cut -d' ' -f1)" = "$(awk '/^jobs_sha256 / {print $2}' locked.txt)"
python3 extract.py
python3 analyze.py | cmp results.txt -
for thing in trace_six singletons pair; do
    python3 "../checks/check_$thing.py" | cmp "../checks/check_$thing.txt" -
done
echo 'Plan, witnesses, coverage and supporting checks passed.'
if [[ ${1:-} == --quick ]]; then exit 0; fi
if [[ -n ${COLUMNS_TRACE:-} ]]; then
    cp "$COLUMNS_TRACE" "$work/trace"
else
    sed -e 's/t.j0!=19/t.j0!=18/' -e 's/t.R10!=252000/t.R10!=120000/' ../isolation/pool.cpp > "$work/scan.cpp"
    g++ -I../isolation -std=c++17 -O3 -fopenmp -DENDPOINT "$work/scan.cpp" -o "$work/scan"
    "$work/scan" < "$work/jobs" > "$work/trace"
fi
python3 extract.py "$work/trace" "$work"
cmp counts.txt "$work/counts.txt"
cmp witnesses.txt "$work/witnesses.txt"
python3 labels.py "$work/trace" | cmp labels.txt -
python3 ../probe/check_subset.py > "$work/direct.cpp"
g++ -std=c++17 -O3 "$work/direct.cpp" -o "$work/direct"
"$work/direct" < "$work/jobs" > "$work/direct-data"
python3 ../probe/check_subset.py "$work/jobs" "$work/trace" "$work/direct-data" | cmp subset.txt -
echo 'Trace, every retained cell and four independent full boxes passed.'
