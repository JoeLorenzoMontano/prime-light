#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B middle.py > "$tmp/sample"
g++ -std=c++17 -O3 -fopenmp -Wall -Wextra audit.cpp -o "$tmp/audit"
"$tmp/audit" < "$tmp/sample"
