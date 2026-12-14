#!/bin/bash
# SPDX-License-Identifier: MIT
# Final Classical Arabic physical checks. Reader hashes come from link certification.
set -euo pipefail
bash run/scripts/resources.sh 'Classical Arabic final font, margin and figure checks'
for t in complete debug sets basics; do
  test -s "run/releases/ar-classical/builds/$t/GATES.json" || exit 1
done
cd_name=run/scripts/ac
for step in progress identity history fonts families font_check font_arrays; do
  python -B "$cd_name/build_$step.py"
done
python -B "$cd_name/build_margin.py" debug
python -B "$cd_name/build_first_margin.py"
python -B "$cd_name/build_table.py" complete debug
python -B "$cd_name/build_clearances.py"
python -B "$cd_name/build_joint.py"
python -B "$cd_name/build_terminal.py"
python -B "$cd_name/build_justifications.py" --draft
if [[ -f run/records/ar-classical/structure/justifications/VIEWS.tsv ]]; then
  python -B "$cd_name/build_justifications.py"
fi
