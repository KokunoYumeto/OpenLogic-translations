#!/bin/bash
# SPDX-License-Identifier: MIT
# The contact sheets are review material. Rendering them is never a page verdict.
set -euo pipefail
t="$1"
bash run/scripts/resources.sh "Modern Arabic $t final renders and binding"
python -B run/scripts/ar/pages.py "$t"
python -B run/scripts/ar/crosscheck.py "$t"
python -B run/scripts/ar/st_binding.py "$t"
python -B run/scripts/ar/font_check.py "$t"
python -B run/scripts/ar/bibliography.py "$t"
if [[ "$t" != debug ]];then python -B run/scripts/ar/alias_links.py "$t";fi
N=$(python -B -c 'import sys,json;g=json.load(open(sys.argv[1])); assert g["automatic_gate"];print(g["pages"])' "run/releases/ar/builds/$t/GATES.json")
python -B run/scripts/ar/contact.py "$t" 1 "$N" >"run/releases/ar/builds/$t/SHEETS.sha256.txt" &
job=$!
python -B run/scripts/ar/reader_guard.py "$t"
wait "$job"
