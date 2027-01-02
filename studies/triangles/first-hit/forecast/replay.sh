#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=${OMP_NUM_THREADS:-8}
python3 plan.py jobs > "$work/jobs"
echo "$(awk '/^jobs_sha256 / {print $2}' locked.txt)  $work/jobs" | sha256sum -c -
python3 plan.py | cmp locked.txt -
python3 score.py | cmp results.txt -
python3 decompose.py | cmp attribution.txt -
python3 diagnose.py | cmp diagnostics.txt -
python3 plot.py | cmp coverage.svg -
echo 'Design, forecasts, primary test, witnesses, decomposition and diagnostics matched.'
case "${1:-}" in
    --quick) exit 0 ;;
    "") ;;
    *) exit 2 ;;
esac
bash build.sh "$work"
if [[ -n ${FORECAST_TRACE:-} ]]; then
    trace=$(realpath "$FORECAST_TRACE")
else
    trace="$work/trace"
    "$work/scan" < "$work/jobs" > "$trace"
fi
python3 collect.py "$trace" "$work"
for t in stages witnesses flags small; do cmp "$work/$t.txt" "$t.txt"; done
python3 check.py "$trace" "$work/jobs"
cp ../columns/{extract,labels}.py "$work/"
ln -s "$PWD/plan.py" "$work/plan.py"
python3 "$work/labels.py" "$trace" | cmp labels.txt -
"$work/direct" < "$work/jobs" > "$work/boxes"
python3 ../probe/check_subset.py "$work/jobs" "$trace" "$work/boxes" | cmp subset.txt -
echo 'Full trace, all reading labels and four additional enumerations matched.'
