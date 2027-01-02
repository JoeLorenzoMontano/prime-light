#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=${OMP_NUM_THREADS:-8}
python3 plan.py | cmp locked.txt -
python3 measure.py | cmp results.txt -
python3 rough.py | cmp rough.txt -
python3 frontier.py | cmp frontier.txt -
python3 diagnostics.py | cmp tail.txt -
(
  cd ../../lean
  lean -DwarningAsError=true -o "$work/Pooled.olean" Pooled.lean
) | cmp pooled.txt -
lean -DwarningAsError=true ../../lean/CubicGate.lean | cmp gate.txt -
LEAN_PATH="$work" lean -DwarningAsError=true "$PWD/PooledData.lean" | cmp scores.txt -
echo 'Plan, scores, model, tails and three Lean files passed.'
if [[ $# == 0 ]]; then exit 0; fi
[[ $# == 1 && $1 == --full ]] || { echo 'Usage: bash replay.sh [--full]' >&2; exit 2; }
python3 plan.py jobs > "$work/jobs"
bash build.sh "$work"
trace="${POOLED_TRACE:-$work/trace}"
if [[ -z "${POOLED_TRACE:-}" ]]; then "$work/scan" < "$work/jobs" > "$trace"; fi
cp plan.py ../forecast/collect.py ../columns/labels.py "$work/"
sed 's/import HERE, R/import R/' ../columns/extract.py > "$work/extract.py"
python3 "$work/collect.py" "$trace" "$work"
for name in flags small stages witnesses; do cmp "$name.txt" "$work/$name.txt"; done
python3 ../forecast/check.py "$trace" "$work/jobs" | cmp independent.txt -
python3 measure.py "$trace" | cmp marks.txt -
python3 diagnostics.py "$trace" | cmp mesh.txt -
"$work/direct" < "$work/jobs" > "$work/boxes"
python3 ../probe/check_subset.py "$work/jobs" "$trace" "$work/boxes" | cmp subset.txt -
python3 "$work/labels.py" "$trace" | cmp labels.txt -
echo 'Trace, two threshold calculations, independent boxes and labels passed.'
