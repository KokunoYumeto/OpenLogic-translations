#!/bin/bash
# SPDX-License-Identifier: MIT
# Keep a short-lived private snapshot while the current production resumes.
set -euo pipefail
num=$1
bash run/scripts/resources.sh "Checkpoint $num, measured snapshot and streamed assembly"
python -B run/scripts/events.py initial
python -B run/scripts/check_log.py
python -B run/scripts/c2_privacy.py
df -h .
home=$PWD
mkdir -p deliveries
snap=$(mktemp -d "$PWD/snapshot-XXXXXXXX")
ln -s "$home/cp" "$snap/cp"
ln -s "$home/deliveries" "$snap/deliveries"
python -B run/scripts/fixed_snapshot.py "$snap/run"
echo "Fixed inputs for $num"
(cd "$snap" && python -B run/scripts/save_c2.py "$num")
for p in FILE_LIST.tsv SPLIT_FILES.tsv CHECKPOINT_LEFT_OUT.tsv LEFT_OUT.tsv records/EXHIBITS.tsv
do if test -f "$snap/run/$p"; then cp "$snap/run/$p" "run/$p"; fi
done
rm -rf -- "$snap"
