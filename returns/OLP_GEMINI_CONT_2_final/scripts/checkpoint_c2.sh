#!/bin/bash
# SPDX-License-Identifier: MIT
set -euo pipefail
num=$1
bash run/scripts/resources.sh "Checkpoint $num, preflight and streaming volumes"
python -B run/scripts/events.py initial
python -B run/scripts/check_log.py
df -h .
python -B run/scripts/save_c2.py "$num"
