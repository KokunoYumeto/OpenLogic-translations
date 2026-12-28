#!/bin/bash
# marks.sh ID (from the folder of Open Logic): one pass of the complete text and of the seven screen books with the protocol of the end-of-proof marks (markrec.tex, markeval.py)
set +e; id=$1; T=$(cd "$(dirname "$0")"; pwd); R=$(pwd); L=$R/locale/$id; [ "$id" = en ] && L=$R
cd "$L"; m=$(grep -a '^ *$pdf_mode' latexmkrc 2>/dev/null | tail -1 | tr -dc 0-9); case $m in 5) e=xelatex;; 4) e=lualatex;; *) e=pdflatex;; esac
export max_print_line=10000
for b in . sets-logic-computation:slc incompleteness-computability:ic boxes-and-diamonds:bd set-theory:settheory intermediate-logic:il what-if:wi sequents-proofs-types:spt; do
  if [ "$b" = . ]; then d=$L; f=open-logic-complete; else d=$L/textbooks/${b%%:*}; f=${b##*:}-screen; fi
  cd "$d" || continue; [ -f $f-$id.aux ] && cp $f-$id.aux zz_$f.aux
  timeout 2400 $e -interaction=nonstopmode -jobname=zz_$f "\\AddToHook{begindocument}{\\input{$T/markrec.tex}}\\input{$f.tex}" > /dev/null 2>&1
  echo "== $id $f ($e): $(python3 -X utf8 "$T/markeval.py" zz_$f.log "$d" "$L" "$R" 2>&1)"
done > /tmp/marks.txt 2>&1
cat /tmp/marks.txt
echo "::notice title=$id marks::proofs $(grep -o 'proofs [0-9]*' /tmp/marks.txt | awk '{s+=$2} END{print s+0}') in 8 books, at a display or list $(grep -o 'display or list [0-9]*' /tmp/marks.txt | awk '{s+=$4} END{print s+0}'), at a wrong place $(grep -o 'wrong place [0-9]*' /tmp/marks.txt | awk '{s+=$3} END{print s+0}'), not decided $(grep -o 'not decided [0-9]*' /tmp/marks.txt | awk '{s+=$3} END{print s+0}')"
