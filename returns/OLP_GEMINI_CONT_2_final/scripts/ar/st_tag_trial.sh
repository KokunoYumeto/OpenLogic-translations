#!/bin/bash
# SPDX-License-Identifier: MIT
set -euo pipefail
base=$PWD
d="$base/ar_temp/mathtag-replay"
phase="$1"
case $phase in before|after|test|choice1|choice2|choice3) ;; *) exit 2 ;; esac
mkdir -p "$d"
mkdir "$d/$phase"
src="$d/$phase/locale/ar"
mkdir -p "$src/tex-cache"
source runtime/work/tex-env.sh
cp -a "$TEXMFCACHE/luatex-cache" "$src/tex-cache/"
export TEXMFCACHE=tex-cache PYTHON=python PYTHONDONTWRITEBYTECODE=1 max_print_line=10000
for sub in trees/en/*;do if [[ "$sub" != trees/en/locale ]];then ln -snf "$base/$sub" "$d/$phase/";fi;done
(cd work/locale/ar && tar -cf - content fonts include photocredits tools open-logic-*.sty open-logic-*.tex open-logic-*.lua latexmkrc COVERAGE.json) | tar -C "$src" -xf -
cd "$src"
python "$base/run/scripts/revision.py" .
e="$base/run/records/superseded/ar-tags"
cp "$base/baseline/ar/open-logic-page-layout.sty" .
if [[ $phase = after ]];then
 python -B "$base/run/scripts/ar/st_tag_fix.py" open-logic-page-layout.sty
elif [[ $phase != before ]]; then
 python -B "$e/fix-no-anchor.py" open-logic-page-layout.sty
 if [[ $phase = choice* ]];then python -B "$e/choices.py" "$phase";fi
fi
cp "$e/probe.tex" .
lualatex -recorder -interaction=nonstopmode -halt-on-error -jobname=probe-ar '\AddToHook{begindocument/before}[olp-credit-field-loader]{\input{\olpath/locale/\ollangid/open-logic-credit-field-direction.sty}}\input{probe.tex}' >../../console 2>&1
cp probe-ar.pdf "$d/$phase.pdf"
cd "$d"
python -B - "$phase" <<'PY'
import fitz,sys
phase=sys.argv[1]
doc=fitz.open(phase+'.pdf')
for i,page in enumerate(doc,1):
 page.get_pixmap(dpi=144,clip=fitz.Rect(360,54,561,760)).save(phase+str(i)+'.png')
PY
