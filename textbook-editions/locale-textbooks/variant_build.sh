#!/bin/bash
# variant_build.sh <lang> <variant> : after release_build.sh <lang> <commit> (which installed min/<lang> in z at that commit), the
# drivers of a script or notation version: open-logic-complete-<variant>.tex and, in each textbook, <p>-{screen,print,print-cover}-<variant>.tex
# (Punjabi Naskh: tb7/gen/pnb_naskh.py writes them). Result lines in tb7/gen/res/<lang>-release.txt, after the release lines:
# "zv <lang> <variant> exit ..." for the complete text, "<time> <lang> <p>-<J>-<variant> exit=..." per book, "variant done <variant> HH:MM".
# Fork 1, 21 Dec 2026.
L=$1; V=$2; F=/f/olp_lang_20261220; R=$F/tb7/gen/res/$L-release.txt; Z=$F/z/OpenLogic/locale/$L; T=$Z/textbooks
cd $Z || exit 1
s=$(date +%s); timeout 3000 latexmk -interaction=nonstopmode -halt-on-error -file-line-error open-logic-complete-$V.tex > open-logic-complete-$V.latexmk.txt 2>&1; e=$?
echo "zv $L $V exit $e $(( $(date +%s)-s )) s pages=$(pdfinfo open-logic-complete-$V-$L.pdf 2>/dev/null | awk '/^Pages/{print $2}') undefined=$(grep -a -c 'Reference .* undefined\|Citation .* undefined' open-logic-complete-$V-$L.log 2>/dev/null)" | tee -a $R
BOOKS="sets-logic-computation:slc incompleteness-computability:ic boxes-and-diamonds:bd sequents-proofs-types:spt set-theory:settheory what-if:wi intermediate-logic:il"
for J in screen print print-cover; do for bp in $BOOKS; do
  d=${bp%%:*}; p=${bp##*:}; cd $T/$d || { echo "no $d" | tee -a $R; continue; }
  s=$(date +%s); timeout 2400 latexmk -r ../../latexmkrc -interaction=nonstopmode -halt-on-error -file-line-error $p-$J-$V.tex > $p-$J-$V.out 2>&1; e=$?
  echo "$(date -u +%H:%M) $L $p-$J-$V exit=$e $(( $(date +%s)-s ))s pages=$(pdfinfo $p-$J-$V-$L.pdf 2>/dev/null | awk '/^Pages/{print $2}') undefined=$(grep -a -c 'Reference .* undefined\|Citation .* undefined' $p-$J-$V-$L.log 2>/dev/null)" | tee -a $R
done; done
echo "variant done $V $(date -u +%H:%M)" | tee -a $R
