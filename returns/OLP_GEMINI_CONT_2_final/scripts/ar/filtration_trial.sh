#!/bin/bash
# SPDX-License-Identifier: MIT
set -euo pipefail
bash run/scripts/measure.sh 'Machrek filtration figures after spacing adjustments'
source runtime/work/tex-env.sh
export TEXMFCACHE=tex-cache max_print_line=10000
dir=ar_temp/figure/both
mkdir "$dir"
cp -a arfixed/complete_machrek/. "$dir"
cp work/locale/ar/{open-logic-latin-name-direction.lua,open-logic-page-layout.sty} "$dir"/locale/ar/
cd "$dir"/locale/ar
python - <<'PY'
from pathlib import Path
pre=Path('open-logic-complete-machrek.tex').read_text().split(r'\input{open-logic-complete.tex}')[0]+Path('open-logic-complete.tex').read_text().split(r'\begin{document}')[0]
S=pre+'\\begin{document}\n'
for name in ['euclidean-filtrations','examples-of-filtrations']:
 p=Path('content/normal-modal-logic/filtrations',name+'.tex')
 s=p.read_text()
 i=s.index(r'\node[world] (w1)',s.index(r'\node[world] (w1)')+1) if name.startswith('euclid') else s.index(r'\node[world] (000)')
 a=s.rindex(r'\begin{tikzpicture}',0,i)
 b=s.index(r'\end{tikzpicture}',i)+len(r'\end{tikzpicture}')
 p.write_text(s[a:b]+'\n')
 S+=r'\begin{center}\input{./'+str(p)+r'}\end{center}'+'\n'
Path('check-fig.tex').write_text(S+r'\end{document}'+'\n')
PY
lualatex -recorder -interaction=nonstopmode -halt-on-error -jobname=check-fig-ar '\AddToHook{begindocument/before}[olp-credit-field-loader]{\input{\olpath/locale/\ollangid/open-logic-credit-field-direction.sty}}\input{check-fig.tex}' >../../fig-console 2>&1 || { tail -20 ../../fig-console;exit 1; }
grep -E 'OLP-(TREE-SPACING|FILTRATION-COLUMN)|Output written' ../../fig-console
python - <<'PY'
import fitz
with fitz.open('check-fig-ar.pdf')as d:
 for pg in d:pg.get_pixmap(dpi=160,clip=fitz.Rect(85,50,545,540)).save('../../figures%d.png'%pg.number)
PY
