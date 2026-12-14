#!/bin/bash
# SPDX-License-Identifier: MIT
# Compact diagnostic for measured Arabic margin placements. Run at workspace root.
set -euo pipefail
base="$PWD"
root="$base/ar_temp/debugmargin"
label=$1
case "$label" in
 control|shifted) ;;
 *) echo 'Choose control or shifted.' >&2; exit 2;;
esac
mkdir -p "$root"
target="$root/$label"
src="$target/locale/ar"
mkdir "$target"
mkdir -p "$src/tex-cache"
source runtime/work/tex-env.sh
cp -a "$TEXMFCACHE/luatex-cache" "$src/tex-cache/"
export PYTHON=python TEXMFCACHE=tex-cache PYTHONDONTWRITEBYTECODE=1 max_print_line=10000
for d in trees/en/*; do
 if [[ "$d" != trees/en/locale ]]; then ln -s "$base/$d" "$target/"; fi
done
(cd work/locale/ar && tar -cf - content fonts include photocredits tools open-logic-*.sty open-logic-*.tex open-logic-*.lua latexmkrc COVERAGE.json) |
 tar -C "$src" -xf -
cd "$src"
python "$base/run/scripts/revision.py" .
# The same driver and initial editorial, part introduction and first chapter.
python - <<'PY'
from pathlib import Path
p=Path('content/content.tex')
p.write_text(p.read_text().split(r'\olimport[propositional-logic]')[0]+r'\end{document}'+'\n')
p=Path('content/sets-functions-relations/sets-functions-relations-complete.tex')
p.write_text(p.read_text().split(r'\olimport[relations]')[0]+r'\OLEndPartHook'+'\n'+r'\end{document}'+'\n')
PY
if [[ "$label" != control ]]; then
 cp "$base/run/scripts/ar/margin_shift.tex" .
 python - <<'TRIAL'
from pathlib import Path as P
p=P('open-logic-debug.tex')
s=p.read_text().replace(r'\begin{document}',r'\input{margin_shift.tex}\begin{document}').replace(r'\tableofcontents*',r'\tableofcontents*\ifOLPInsertPage\clearpage\noindent اختبار\clearpage\fi')
p.write_text(s)
TRIAL
fi
job=open-logic-debug-ar
for pass in 1 2 3 4; do
 echo "$label $pass"
 mkdir "../../pass$pass"
 lualatex -recorder -interaction=nonstopmode -halt-on-error -jobname="$job" \
 '\AddToHook{begindocument/before}[olp-credit-field-loader]{\input{\olpath/locale/\ollangid/open-logic-credit-field-direction.sty}}\input{open-logic-debug.tex}' >"../../pass$pass/console" 2>&1
 cp "$job".{aux,log,pdf} "../../pass$pass/"
done
