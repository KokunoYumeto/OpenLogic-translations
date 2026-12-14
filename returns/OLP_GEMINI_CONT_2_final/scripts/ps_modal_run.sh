#!/bin/bash
# SPDX-License-Identifier: MIT
# Carry forward converged auxiliary files. Require byte-stable pagination.
set -euo pipefail
root=$PWD
job=$1
[[ "$job" == "complete" || "$job" == "debug" ]]
export OLP_JOB="$job" OLP_PAGE_WORKERS="${OLP_PAGE_WORKERS:-3}" OLP_LINK_RECEIPT="$root/psfinal/$job"
base=psfinal/$job
target=$base/locale/ps
old=psreaders/$job/locale/ps
bash run/scripts/resources.sh "Pashto $job proof table spacing build"
mkdir -p "$target"
for d in trees/en/*; do if [[ ${d##*/} != locale ]]; then ln -sfn "$root/$d" "$base"/; fi; done
tar -C work/locale/ps --exclude=.git --exclude=upstream --exclude=edition --exclude=provenance --exclude=evidence --exclude=releases --exclude=readers --exclude=ps-Arab-PK -cf - . | tar -C "$target" -xf -
name=open-logic-$job-ps
for suffix in aux bbl out toc thm pcr;do
 if test -f "$old/$name.$suffix";then cp "$old/$name.$suffix" "$target"/;fi
done
python -B run/scripts/revision.py "$target"
python - "$target/open-logic-$job.tex" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1])
anchor=Path('run/scripts/ps/linked-ps.tex').read_bytes()
patch=Path('run/scripts/ps/modal-clearance.tex').read_bytes()
s=p.read_bytes();assert s.count(anchor)==1
if patch not in s:p.write_bytes(s.replace(anchor,patch+anchor))
PY
source runtime/work/tex-env.sh
export PYTHON=python max_print_line=10000
cd "$target"
python -B tools/update_coverage.py --upstream ../.. > ../../console 2>&1
xelatex -no-pdf -interaction=nonstopmode -halt-on-error -recorder --jobname="$name" "open-logic-$job.tex" >> ../../console 2>&1
for suffix in aux bbl out toc thm pcr;do
 if test -f "$name.$suffix";then
 cmp "$root/$old/$name.$suffix" "$name.$suffix"
 fi
done
echo 'Stable auxiliary files verified for proof-table pass' >> ../../console
(cd "$root"; bash run/scripts/resources.sh "Pashto $job final parallel link checks")
python -B "$root/run/scripts/ps_debug_links.py" -E -o "$name.pdf" "$name.xdv" >> ../../console 2>&1
