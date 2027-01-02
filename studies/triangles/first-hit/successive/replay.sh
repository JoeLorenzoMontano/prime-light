#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=${OMP_NUM_THREADS:-8}
python3 design.py | cmp locked.txt -
python3 design.py jobs > "$work/jobs"
echo "$(awk '/^jobs_sha256 /{print $2}' locked.txt)  $work/jobs" | sha256sum -c -
python3 score.py | cmp results.txt -
echo 'List, score, table identities and witnesses matched.'
case "${1:-}" in
  --quick) exit 0 ;;
  "") ;;
  *) exit 2 ;;
esac
python3 ../halves/plan.py jobs > "$work/train_jobs"
echo "$(awk '/^jobs_sha256 /{print $2}' ../halves/locked.txt)  $work/train_jobs" | sha256sum -c -
sed 's/t.R10!=252000/t.R10!=150000/' ../isolation/pool.cpp > "$work/scan.cpp"
g++ -I../isolation -std=c++17 -O3 -fopenmp -DENDPOINT "$work/scan.cpp" -o "$work/scan"
if [[ -n ${HALVES_TRACE:-} ]]; then
    old=$(realpath "$HALVES_TRACE")
else
    old="$work/old"
    "$work/scan" < "$work/train_jobs" > "$old"
fi
if [[ -n ${SUCCESSIVE_TRACE:-} ]]; then
    new=$(realpath "$SUCCESSIVE_TRACE")
else
    new="$work/new"
    "$work/scan" < "$work/jobs" > "$new"
fi
python3 marks.py train "$old" "$work"
python3 marks.py evaluate "$new" "$work"
python3 all_positions.py "$new" | cmp ten.txt -
for table in train counts witnesses mesh endpoint; do
    cmp "$table.txt" "$work/$table.txt"
done
cp ../columns/{extract,labels}.py "$work/"
ln -s "$PWD/design.py" "$work/plan.py"
python3 "$work/labels.py" "$new" | cmp labels.txt -
python3 ../probe/check_subset.py | sed 's/assert(j==18/assert(j==19/' > "$work/direct.cpp"
g++ -std=c++17 -O3 "$work/direct.cpp" -o "$work/direct"
"$work/direct" < "$work/jobs" > "$work/boxes"
python3 ../probe/check_subset.py "$work/jobs" "$new" "$work/boxes" | cmp subset.txt -
echo 'Both samples, stage comparisons, endpoint check, all new labels and four direct enumerations matched.'
