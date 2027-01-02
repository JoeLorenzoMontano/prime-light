#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python plan.py | cmp locked.txt -
python plan.py jobs > "$work/jobs"
echo "$(awk '/^jobs_sha256 /{print $2}' locked.txt)  $work/jobs" | sha256sum -c -
python score.py | cmp results.txt -
lean -DwarningAsError=true ../../lean/MomentCoverage.lean | cmp moment_lean.txt -
if [[ ${1:-} == --full ]]; then
  bash ../forecast/build.sh "$work"
  OMP_NUM_THREADS=${OMP_NUM_THREADS:-8} "$work/scan" < "$work/jobs" > "$work/trace"
  python collect.py "$work/trace" "$work"
  for f in stages witnesses flags small; do cmp "$work/$f.txt" "$f.txt"; done
  python ../forecast/check.py "$work/trace" "$work/jobs" | cmp independent.txt -
  mkdir "$work/labelcheck"
  cp ../columns/{extract,labels}.py "$work/labelcheck/"
  ln -s "$PWD/plan.py" "$work/labelcheck/plan.py"
  JOBS=${JOBS:-4} python "$work/labelcheck/labels.py" "$work/trace" | cmp labels.txt -
fi
echo 'Placement replay matched.'
