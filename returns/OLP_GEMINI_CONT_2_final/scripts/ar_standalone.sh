#!/bin/bash
# SPDX-License-Identifier: MIT
set -euo pipefail
job=$1; [[ "$job" == sets || "$job" == basics ]]
root=$PWD
bash run/scripts/resources.sh "Arabic stand-alone $job build"
s=ar_standalone/$job
mkdir -p "$s"/locale/ar/content/sets-functions-relations/sets/tex-cache
source runtime/work/tex-env.sh
cp -a "$TEXMFCACHE/luatex-cache" "$s/locale/ar/content/sets-functions-relations/sets/tex-cache/"
export TEXMFCACHE=tex-cache PYTHON=python PYTHONDONTWRITEBYTECODE=1 max_print_line=10000
for d in trees/en/*; do
 if [[ ${d##*/} != locale ]]; then ln -sfn "$root/$d" "$s/";fi
done
tar -C work/locale/ar -cf - content fonts include photocredits tools $(cd work/locale/ar && printf '%s\n' open-logic-*.sty open-logic-*.tex open-logic-*.lua) latexmkrc COVERAGE.json |tar -C "$s/locale/ar" -xf -
cd "$s/locale/ar/content/sets-functions-relations/sets"
python -B "$root/run/scripts/revision.py" .
latexmk -g -e '$max_repeat=10' -lualatex -interaction=nonstopmode -halt-on-error "$job" > "$root/$s/console" 2>&1
