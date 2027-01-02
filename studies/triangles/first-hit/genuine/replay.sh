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
python3 forecast.py jobs > "$work/jobs"
digest=$(awk '/^jobs_sha256 / {print $2}' forecast.txt)
echo "$digest  $work/jobs" | sha256sum -c -
python3 forecast.py | cmp forecast.txt -
python3 extract.py | cmp verified.txt -
python3 analyze.py | cmp results.txt -
python3 lower.py | cmp lower.txt -
python3 hazards.py | cmp hazards.txt -
python3 ../checks/check_early.py | cmp ../checks/check_early.txt -
echo "Digest, forecasts, witnesses, test, interval diagnostics and finite algebra matched."
if [[ ${1:-} == --quick ]]; then exit 0; fi
if [[ -n ${GENUINE_TRACE:-} ]]; then
    ln -s "$(realpath "$GENUINE_TRACE")" "$work/trace"
else
    sed -e 's/t.j0!=19/t.j0!=18/' -e 's/t.R10!=252000/t.R10!=215519/' ../isolation/pool.cpp > "$work/scan.cpp"
    g++ -I../isolation -std=c++17 -O3 -fopenmp -DENDPOINT "$work/scan.cpp" -o "$work/scan"
    "$work/scan" < "$work/jobs" > "$work/trace"
fi
python3 extract.py "$work/trace" "$work"
cmp witnesses.txt "$work/witnesses.txt"
cmp initial.txt "$work/initial.txt"
python3 hazards.py "$work/trace" | cmp marks.txt -
python3 ../probe/check_subset.py > "$work/direct.cpp"
g++ -std=c++17 -O3 "$work/direct.cpp" -o "$work/direct"
"$work/direct" < "$work/jobs" > "$work/direct-data"
python3 ../probe/check_subset.py "$work/jobs" "$work/trace" "$work/direct-data" | cmp subset.txt -
echo "Full extraction, late marks and independent four-box enumeration matched."
