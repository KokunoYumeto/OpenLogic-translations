#!/bin/bash
# SPDX-License-Identifier: MIT
# Check the rule offsets and graph geometry before the next pass finishes.
set -euo pipefail
t="$1"
d=run/records/superseded/ar-reprint1
bash run/scripts/measure.sh "Arabic reprint first-pass geometry $t"
python -B run/scripts/ar/links_figures.py after "$t" "$d" "$d/rules"
python -B run/scripts/ar/links_edges.py after "$t" "$d" "$d/edges"
