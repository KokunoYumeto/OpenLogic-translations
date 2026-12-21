#!/bin/bash
# release_build.sh <lang> <commit> <date> : everything a release holds, built at <commit> of the language's repository (min/<lang> must
# be that commit): b2.sh reinstalls min/<lang> as locale/<lang> of the build tree with the commit in .git/gitHeadInfo.gin and typesets
# the complete text; then SLC and the six books (screen, print, print cover), then one cover image per book (first page of the screen
# PDF, as the textbook Makefiles do with convert). Result lines in tb7/gen/res/<lang>-release.txt.
L=$1; H=$2; DT=$3; F=/f/olp_lang_20261220; R=$F/tb7/gen/res/$L-release.txt; T=$F/z/OpenLogic/locale/$L/textbooks
cd $F && bash b2.sh z $L $L $H $DT | tee -a $R
BOOKS="sets-logic-computation:slc incompleteness-computability:ic boxes-and-diamonds:bd sequents-proofs-types:spt set-theory:settheory what-if:wi intermediate-logic:il"
for J in screen print print-cover; do for bp in $BOOKS; do
  d=${bp%%:*}; p=${bp##*:}; cd $T/$d || { echo "no $d" | tee -a $R; continue; }
  s=$(date +%s); timeout 2400 latexmk -r ../../latexmkrc -interaction=nonstopmode -halt-on-error -file-line-error $p-$J.tex > $p-$J.out 2>&1; e=$?
  echo "$(date -u +%H:%M) $L $p-$J exit=$e $(( $(date +%s)-s ))s pages=$(pdfinfo $p-$J-$L.pdf 2>/dev/null | awk '/^Pages/{print $2}') undefined=$(grep -a -c 'Reference .* undefined\|Citation .* undefined' $p-$J-$L.log 2>/dev/null)" | tee -a $R
done; done
for bp in $BOOKS; do d=${bp%%:*}; p=${bp##*:}; pdftoppm -f 1 -l 1 -r 90 -singlefile -png $T/$d/$p-screen-$L.pdf $T/$d/$p-$L && echo "png $p $(python -I -c "import sys; from PIL import Image; print('%dx%d' % Image.open(sys.argv[1]).size)" "$(cygpath -m $T/$d/$p-$L.png)")" | tee -a $R; done   # first page at 90 dpi (450x720), as in the earlier releases; ImageMagick here has no Ghostscript
echo "done $(date -u +%H:%M)" | tee -a $R
