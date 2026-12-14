#!/bin/bash
# SPDX-License-Identifier: MIT
set -euo pipefail
bash run/scripts/measure.sh 'Arabic two-model diagram, isolated input-buffer trial'
root=$PWD
source runtime/work/tex-env.sh
export TEXMFCACHE=tex-cache max_print_line=10000
mkdir -p ar_temp/figure
cp -a arfixed/complete ar_temp/figure/test
cd ar_temp/figure/test/locale/ar
cat "$root"/run/scripts/ar/diagram.lua >>open-logic-latin-name-direction.lua
python - <<'PY'
from pathlib import Path
pre=Path('open-logic-complete.tex').read_text().split(r'\begin{document}')[0]
p=Path('content/model-theory/lindstrom/ls-property.tex')
s=p.read_text()
p.write_text(s[s.index(r'\begin{figure}'):s.index(r'\end{figure}')]+r'\end{figure}'+'\n')
Path('fig-example.tex').write_text(pre+r'''\begin{document}
نص الاختبار في هذه الفقرة.
\input{./content/model-theory/lindstrom/ls-property.tex}
\end{document}
''')
PY
lualatex -recorder -interaction=nonstopmode -halt-on-error -jobname=fig-example-ar '\AddToHook{begindocument/before}[olp-credit-field-loader]{\input{\olpath/locale/\ollangid/open-logic-credit-field-direction.sty}}\input{fig-example.tex}' >../../fig-console 2>&1 || { tail -28 ../../fig-console;exit 1; }
grep -E 'OLP-LS-DIAGRAM|Output written' ../../fig-console
