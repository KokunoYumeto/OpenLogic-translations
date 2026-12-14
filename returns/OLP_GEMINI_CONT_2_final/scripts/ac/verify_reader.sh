#!/bin/bash
# SPDX-License-Identifier: MIT
# Run from the scratch project root as soon as LuaLaTeX has converged.
set -euo pipefail
t="$1"
case "$t" in complete|debug|sets|basics) ;; *) exit 2;; esac
s=run/scripts/ac
p=${BUILD_ROOT:-acresolved}/"$t"
d=run/releases/ar-classical/builds/"$t"
test -f "$p/CONVERGED"
if [[ -f "$p/SUPERSEDED" ]]; then echo "Pre-repair reader excluded from the final gates.";exit 0;fi
bash run/scripts/resources.sh "ac-$t-link-and-page-checks"
(
 if [[ ! -e "$p/review/SHEETS.tsv" ]]; then python -B -u "$s/pages.py" preview "$t"; fi
) & r=$!
while [[ ! -s "$d/NATIVE.json" ]]; do sleep 2; done
python -B -u "$s/pages.py" project "$t"
if [[ "$t" == complete || "$t" == debug ]]; then
  python -B -u "$s/outline_apply.py" "$t"
fi
python -B -u "$s/figures.py" "$t" & f=$!
python -B -u "$s/pages.py" health "$t"
(
 python -B -u "$s/st_qed.py" "$t"
 python -B -u "$s/st_qed_notes.py" magnify "$t"
 python -B -u "$s/st_qed_aux.py" "$t"
 python -B -u "$s/clearance.py" "$t"
) & q=$!
python -B -u "$s/relations.py" "$t" & g=$!
python -B -u "$s/pages.py" guard "$t"
wait "$r"
python -B -u "$s/pages.py" identity "$t"
python -B -u "$s/latin.py" "$t" & l=$!
if [[ "$t" == complete || "$t" == debug ]]; then
 python -B -u "$s/inference_bars.py" scan "$t" & ib=$!
 python -B -u "$s/perm_evidence.py" "$t"
fi
python -B -u "$s/reader_order.py" "$t"
if [[ -n "${ib:-}" ]]; then wait "$ib"; fi
wait "$l"
wait "$q"
wait "$f"
wait "$g"
