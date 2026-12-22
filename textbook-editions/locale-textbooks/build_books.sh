#!/bin/bash
# build_books.sh <lang> <job suffix: screen|print|print-cover> <book dir:prefix>... : copies the generated books into the build
# tree (Richard's 0c87d6b9 tree with the locale at locale/<lang>) and typesets them one after another; one result line per book
L=$1; J=$2; shift 2
G=/f/olp_lang_20261220/tb7/gen/out/$L/textbooks; T=/f/olp_lang_20261220/z/OpenLogic/locale/$L/textbooks
R=/f/olp_lang_20261220/tb7/gen/res; mkdir -p $R
export max_print_line=10000
for bp in "$@"; do
  d=${bp%%:*}; p=${bp##*:}
  mkdir -p $T/$d && cp -r $G/$d/. $T/$d/
  cd $T/$d || continue
  s=$(date +%s)
  timeout 2400 latexmk -r ../../latexmkrc -interaction=nonstopmode -halt-on-error -file-line-error $p-$J.tex > $p-$J.out 2>&1; e=$?
  log=$p-$J-$L.log; pdf=$p-$J-$L.pdf
  pages=$(pdfinfo $pdf 2>/dev/null | awk '/^Pages/{print $2}')
  over=$(grep -a -o 'Overfull \\hbox ([0-9.]*pt' $log 2>/dev/null | grep -o '[0-9.]*' | awk '$1>2{n++} END{print n+0}')
  maxo=$(grep -a -o 'Overfull \\[hv]box ([0-9.]*pt' $log 2>/dev/null | grep -o '[0-9.]*' | sort -n | tail -1)
  undef=$(grep -a -c 'Reference .* undefined\|Citation .* undefined' $log 2>/dev/null)
  err=$(grep -a -m1 -E '^.{0,200}:[0-9]+: ' $log 2>/dev/null | cut -c1-180)
  echo "$(date -u +%H:%M) $L $p-$J exit=$e $(( $(date +%s)-s ))s pages=${pages:-none} overfull>2pt=$over max=${maxo:-0}pt undefined=$undef ${err}" | tee -a $R/$L.txt
done
