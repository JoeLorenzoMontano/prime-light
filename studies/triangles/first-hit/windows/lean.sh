#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"/../../lean
lean --version
lean -DwarningAsError=true WindowGram.lean | cmp records/windowgram.txt -
lean -DwarningAsError=true Isolation.lean | cmp records/isolation.txt -
echo 'WindowGram and Isolation passed.'
