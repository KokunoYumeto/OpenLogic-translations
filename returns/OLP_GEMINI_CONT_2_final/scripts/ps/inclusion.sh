#!/bin/bash
# SPDX-License-Identifier: MIT
set -eu
s=psreaders/complete/locale/ps
d=run/releases/ps/builds/complete
mkdir -p "$d"
python -B work/locale/ps/tools/update_coverage.py --locale "$s" --audit open-logic-complete-ps --out run/records/ps/COMPLETE_INCLUSION.json
cp "$s/open-logic-complete-ps.coverage.csv" "$d/INCLUSION.csv"
cp run/records/ps/COMPLETE_INCLUSION.json "$d/INCLUSION.json"
python -B run/scripts/ps/coverage_sync.py
for code in 'OLP disjunction alias active for seq' 'OLP disjunction alias active for ntd' 'OLP conjunction frame on folio' 'OLP next conditional frame after folio';do
 grep -F "$code" "$s/open-logic-complete-ps.log"
done
