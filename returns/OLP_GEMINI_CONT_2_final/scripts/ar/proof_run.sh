#!/bin/bash
# SPDX-License-Identifier: MIT
set -euo pipefail
export BUILD_ROOT=arproofs WARM_PASS=Trees PYTHONDONTWRITEBYTECODE=1
t="$1"
bash run/scripts/ar/build.sh "$t" &
p=$!
while [[ ! -e "$BUILD_ROOT/$t/console" ]];do kill -0 "$p";sleep 1;done
for n in 1 2 3 4; do
 python -B run/scripts/ar/snapshot_trial.py "$t" "$n" >"ar_temp/proofs-$t-$n.log" 2>&1 &
done
wait "$p"
wait
