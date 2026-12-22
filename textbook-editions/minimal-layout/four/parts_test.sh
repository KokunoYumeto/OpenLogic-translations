#!/bin/bash
# parts_test.sh <lang> : one section, one chapter and one part typeset on their own in the build tree z, the way the README says
# (latexmk -r <path>/latexmkrc in the file's folder); one result line per file in fork2/res/<lang>-parts.txt
L=$1; T=/f/olp_lang_20261220/z/OpenLogic/locale/$L; R=/f/olp_lang_20261220/fork2/res/$L-parts.txt; mkdir -p /f/olp_lang_20261220/fork2/res; : > $R
export max_print_line=10000 TEXINPUTS="F:/olp_lang_20261220/texmf//;"
for x in content/first-order-logic/completeness:introduction:../../../latexmkrc content/first-order-logic/completeness:completeness:../../../latexmkrc content/methods:methods:../../latexmkrc; do
  IFS=: read -r d f rc <<< "$x"; cd $T/$d || { echo "no $d" | tee -a $R; continue; }
  [ -f $f.tex ] || { echo "no $d/$f.tex" | tee -a $R; continue; }
  s=$(date +%s); timeout 1200 latexmk -r $rc -interaction=nonstopmode -halt-on-error -file-line-error $f.tex > $f.out 2>&1; e=$?
  echo "$L $d/$f exit=$e $(( $(date +%s)-s ))s pages=$(pdfinfo $f-$L.pdf 2>/dev/null | awk '/^Pages/{print $2}') $(grep -a -m1 -E '^.{0,200}:[0-9]+: ' $f-$L.log 2>/dev/null | cut -c1-160)" | tee -a $R
done
