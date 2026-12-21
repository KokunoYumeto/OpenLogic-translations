#!/bin/bash
# b2.sh <tree m|z> <lang> <langid> : installs min/<lang> in the tree, typesets the complete text, result line in res2/
T=$1; L=$2; I=$3; D=/f/olp_lang_20261220/$T/OpenLogic/locale/$I; mkdir -p /f/olp_lang_20261220/res2; rm -rf "$D"; mkdir -p "$D/.git"; cp -r ${SRC:-/f/olp_lang_20261220/min/$L}/. "$D/"; cd "$D" || exit 1
H=${4:-0000000000000000000000000000000000000000}; DT=${5:-2026-12-20}
printf '\\usepackage[%%%%\n    shash={%s},\n    lhash={%s},\n    authname={KokunoYumeto},\n    authemail={noreply},\n    authsdate={%s},\n    authidate={%s},\n    commname={KokunoYumeto},\n    commemail={noreply},\n    commsdate={%s},\n    commidate={%s},\n    refnames={ (HEAD -> main)},\n    firsttagdescribe={},\n    reltag={}\n]{gitexinfo}\n' "${H:0:9}" "$H" "$DT" "$DT" "$DT" "$DT" > .git/gitHeadInfo.gin
[ -n "$BR" ] && sed -i "s/(HEAD -> main)/(HEAD -> $BR)/" .git/gitHeadInfo.gin   # the branch the commit is on, if not main (BR=ar-classical)
export max_print_line=10000; [ $T = z ] && export TEXINPUTS="F:/olp_lang_20261220/texmf//;"
J=open-logic-complete; s=$(date +%s); timeout 3000 latexmk -interaction=nonstopmode -halt-on-error -file-line-error $J.tex > $J.latexmk.txt 2>&1; e=$?
echo "$T $I exit $e $(( $(date +%s)-s )) s $(grep -a -o 'Output written on.*' $J-$I.log | tail -1) $(grep -a -m1 -E '^.{0,200}:[0-9]+: ' $J-$I.log | cut -c1-200)" | tee /f/olp_lang_20261220/res2/$T-$I.txt
