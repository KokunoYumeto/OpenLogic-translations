#!/bin/bash
# release_build4.sh <lang> <commit> <date> [workers] : what tb7/gen/release_build.sh does (the same files, the same result lines in
# tb7/gen/res/<lang>-release.txt, read by publish_release.sh), but the books are typeset by <workers> (default 2) while the complete text is
# being typeset. A print cover comes after its print PDF, whose page count it reads. Fork 2, Claude Opus 5.6 at effort max, 21 Dec 2026
if [ "$1" = job ]; then   # job <lang> <dir> <prefix> <kind>...
  L=$2; d=$3; p=$4; shift 4; F=/f/olp_lang_20261220; R=$F/tb7/gen/res/$L-release.txt; export max_print_line=10000
  cd $F/z/OpenLogic/locale/$L/textbooks/$d || { echo "no $d" >> $R; exit 0; }
  for J in "$@"; do
    s=$(date +%s); timeout 2400 latexmk -r ../../latexmkrc -interaction=nonstopmode -halt-on-error -file-line-error $p-$J.tex > $p-$J.out 2>&1; e=$?
    echo "$(date -u +%H:%M) $L $p-$J exit=$e $(( $(date +%s)-s ))s pages=$(pdfinfo $p-$J-$L.pdf 2>/dev/null | awk '/^Pages/{print $2}') undefined=$(grep -a -c 'Reference .* undefined\|Citation .* undefined' $p-$J-$L.log 2>/dev/null)" >> $R
  done; exit 0
fi
L=$1; H=$2; DT=$3; N=${4:-2}; F=/f/olp_lang_20261220; R=$F/tb7/gen/res/$L-release.txt; T=$F/z/OpenLogic/locale/$L/textbooks; G=$F/z/OpenLogic/locale/$L/.git/gitHeadInfo.gin
cd $F; [ ${#H} = 40 ] || { echo "the full commit is needed"; exit 1; }
rm -f $G; echo "start $H $(date -u +%H:%M)" >> $R
(bash b2.sh z $L $L $H $DT >> $R 2>/dev/null) & B=$!
until [ -f $G ] && grep -q "$H" $G; do sleep 1; done; sleep 2
BOOKS="sets-logic-computation:slc incompleteness-computability:ic boxes-and-diamonds:bd sequents-proofs-types:spt set-theory:settheory what-if:wi intermediate-logic:il"
{ for bp in $BOOKS; do echo "${bp%%:*} ${bp##*:} print print-cover"; done; for bp in $BOOKS; do echo "${bp%%:*} ${bp##*:} screen"; done; } | sed "s/^/$L /" | xargs -P $N -L 1 bash $F/fork2/release_build4.sh job
wait $B
for bp in $BOOKS; do d=${bp%%:*}; p=${bp##*:}; pdftoppm -f 1 -l 1 -r 90 -singlefile -png $T/$d/$p-screen-$L.pdf $T/$d/$p-$L && echo "png $p $(python -I -c "import sys; from PIL import Image; print('%dx%d' % Image.open(sys.argv[1]).size)" "$(cygpath -m $T/$d/$p-$L.png)")" >> $R; done
echo "done $(date -u +%H:%M)" >> $R; sed -n "/start $H/,\$p" $R
