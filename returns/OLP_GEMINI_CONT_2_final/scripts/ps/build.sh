#!/bin/bash
# SPDX-License-Identifier: MIT
set -eu
base=$PWD
t=$1
where=${BUILD_ROOT:-psbuilds}/$t
bash run/scripts/measure.sh "Pashto build $t"
source runtime/work/tex-env.sh
export PYTHON=python max_print_line=10000
mkdir -p "$where"/locale/ps
for d in trees/en/*; do if [[ ${d##*/} != locale ]]; then ln -sfn "$base/$d" "$where"/; fi; done
tar -C work/locale/ps --exclude=.git --exclude=upstream --exclude=edition --exclude=provenance --exclude=evidence --exclude=releases --exclude=readers --exclude=ps-Arab-PK -cf - . | tar -C "$where/locale/ps" -xf -
cd "$where/locale/ps"
find . -type f -not -name '*-ps.*' -print0 |sort -z |xargs -0 sha256sum > ../../build-input.tsv
if [[ "$t" = basics || "$t" = sets ]]; then
 cd content/sets-functions-relations/sets
else
 t=open-logic-$t
fi
python "$base/run/scripts/revision.py" .
if [[ "${TRIAL:-}" == "1" ]]; then
 python tools/update_coverage.py --upstream ../.. >"$base/$where/preflight" 2>&1
 xelatex -no-pdf -jobname="$t-ps" -interaction=nonstopmode -halt-on-error "$t.tex" > "$base/$where/console" 2>&1
 exit
fi
latexmk -g -e '$max_repeat=10' -xelatex -interaction=nonstopmode -halt-on-error "$t" > "$base/$where/console" 2>&1
