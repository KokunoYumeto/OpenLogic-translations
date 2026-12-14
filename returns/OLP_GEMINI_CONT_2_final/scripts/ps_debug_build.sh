#!/bin/bash
# SPDX-License-Identifier: MIT
# Run in the working tree root. The original preflight and saved
# reference files are used. latexmk runs the target to convergence.
set -euo pipefail
root=$PWD
job=${1:-debug}
[[ "$job" == "complete" || "$job" == "debug" ]] || exit 1
export OLP_JOB="$job" OLP_PAGE_WORKERS="${OLP_PAGE_WORKERS:-4}"
base=psreaders/$job
target=$base/locale/ps
bash run/scripts/resources.sh "Pashto $job build from saved auxiliary files"
mkdir -p "$target" run/records/ps/"$job"
for d in trees/en/*; do if [[ ${d##*/} != locale ]]; then ln -sfn "$root/$d" "$base"/; fi; done
tar -C work/locale/ps --exclude=.git --exclude=upstream --exclude=edition --exclude=provenance --exclude=evidence --exclude=releases --exclude=readers --exclude=ps-Arab-PK -cf - . | tar -C "$target" -xf -
cp cp/records/ps/arrow_input/"$job"/open-logic-"$job"-ps.* "$target"/
python -B run/scripts/revision.py "$target"
python -B run/scripts/ps_debug_review.py inputs "$job"
source runtime/work/tex-env.sh
export PYTHON=python max_print_line=10000
cd "$target"
latexmk -g -e '$max_repeat=10' -xdv -interaction=nonstopmode -halt-on-error open-logic-$job > ../../console 2>&1
(cd "$root"; bash run/scripts/resources.sh "Pashto $job XDV conversion and independent link geometry checks")
python -B "$root/run/scripts/ps_debug_links.py" -E -o open-logic-$job-ps.pdf open-logic-$job-ps.xdv >> ../../console 2>&1
