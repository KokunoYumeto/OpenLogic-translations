#!/bin/bash
# SPDX-License-Identifier: MIT
# Run from root after ps_debug_build.sh. Existing review files are preserved
# in the attached CP09. Move the working copies aside to prevent stale reuse.
set -euo pipefail
job=${1:-debug}
[[ "$job" == "complete" || "$job" == "debug" ]] || exit 1
export PYTHONPATH=run/scripts/ps:run/scripts OPENBLAS_NUM_THREADS=1
bash run/scripts/resources.sh "Pashto $job final page rendering, font binding, and proof checks"
book=psreaders/$job/locale/ps/open-logic-$job-ps
old=psreaders/$job/prior
if [[ "${2:-}" != 'resume' ]]; then
 test -s "$book.pdf" && test -s "$book.olp-links.json.gz" && test -s "$book.log" || exit 1
 mkdir -p "$old" run/records/ps/"$job"
 for file in "run/releases/ps/builds/$job" "run/releases/ps/PAGE_RECORDS_$job.tsv" "run/records/ps/structure/qed/$job" "run/records/ps/views/$job" "run/records/ps/comparison/$job.tsv" "run/records/ps/comparison/$job-first.tsv";do
    if [[ -e "$file" ]]; then
      mkdir -p "$old/$(dirname "$file")"
      mv "$file" "$old/$file"
    fi
 done
 python -B run/scripts/ps/pages.py "$job"
fi
script(){ python -B "run/scripts/ps/$1.py" "$job" "${@:2}"; }
review(){ python -B run/scripts/ps_debug_review.py "$1" "$job"; }
review index
script st_binding
if [[ "$job" == complete ]];then
 python -B work/locale/ps/tools/update_coverage.py --locale psreaders/complete/locale/ps --audit open-logic-complete-ps --out run/records/ps/COMPLETE_INCLUSION.json
 script alias_links
 for marker in 'OLP disjunction alias active for seq' 'OLP disjunction alias active for ntd' 'OLP conjunction frame on folio' 'OLP next conditional frame after folio';do grep -F "$marker" "$book.log"; done
else
 grep -F "OLP negation frame on folio" "$book.log"
fi
script arrow_check
script crosscheck
script link_evidence
pids=()
( script st_qed && script st_qed_aux && script st_qed_notes magnify ) & pids+=($!)
( script margin_check && if [[ "$job" == debug ]]; then python -B run/scripts/ps/margin_metrics.py; fi ) & pids+=($!)
script frame_check & pids+=($!)
script reader_guard & pids+=($!)
review fonts & pids+=($!)
review details & pids+=($!)
failed=0
for p in "${pids[@]}"; do wait "$p" || failed=1; done
exit "$failed"
