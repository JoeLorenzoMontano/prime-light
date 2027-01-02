#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-8}
case "${1:-}" in
    --quick|"") ;;
    *) echo "Usage: bash replay.sh [--quick]" >&2; exit 2 ;;
esac
export OPENBLAS_NUM_THREADS=1
python3 plan.py jobs > "$work/jobs"
digest=$(awk '/^jobs_sha256 / {print $2}' locked.txt)
echo "$digest  $work/jobs" | sha256sum -c -
python3 plan.py | cmp locked.txt -
python3 analyze.py pairs | cmp pairs.txt -
python3 analyze.py summary | cmp results.txt -
python3 small.py | cmp small.txt -
python3 spacing.py | cmp spacing.txt -
python3 ../checks/check_logmass.py | cmp ../checks/check_logmass.txt -
echo "Digest, pairs, summary, small reconstruction and rational inequalities matched."
if [[ ${1:-} == --quick ]]; then exit 0; fi
if [[ -n ${TONES_TRACE:-} ]]; then
    ln -s "$(realpath "$TONES_TRACE")" "$work/trace"
else
    sed -e 's/t.j0!=19/t.j0!=18/' -e 's/t.R10!=252000/t.R10!=215519/' ../isolation/pool.cpp > "$work/scan.cpp"
    g++ -I../isolation -std=c++17 -O3 -fopenmp -DENDPOINT "$work/scan.cpp" -o "$work/scan"
    "$work/scan" < "$work/jobs" > "$work/trace"
fi
python3 analyze.py extract "$work/trace" | cmp late.txt -
python3 ../probe/check_subset.py > "$work/direct.cpp"
g++ -std=c++17 -O3 "$work/direct.cpp" -o "$work/direct"
"$work/direct" < "$work/jobs" > "$work/direct-data"
python3 ../probe/check_subset.py "$work/jobs" "$work/trace" "$work/direct-data" | cmp subset.txt -
echo "Full extraction and independent four-box enumeration matched."
