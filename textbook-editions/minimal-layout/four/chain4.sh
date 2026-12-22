#!/bin/bash
# chain4.sh <l> <full commit> <tag> "<date words>" [workers] : the release build of <l>, then the checks, and only if all pass the release and the language record; runs without anybody at the keyboard.
# sixth argument nobuild: the build is there already; seventh argument looked: the overflows over 10pt have been looked at and do no harm.
# Everything goes to fork2/res/chain_<l>.txt; its last line begins with RELEASED or with STOPPED and the reason. Fork 2, Claude Opus 5.6 at effort max, 22 Dec 2026
L=$1; C=$2; TAG=$3; DW=$4; N=${5:-1}; F=/f/olp_lang_20261220; O=$F/fork2/res/chain_$L.txt; Z=$F/z/OpenLogic/locale/$L
cd $F; [ ${#C} = 40 ] && [ -n "$DW" ] || { echo "usage: chain4.sh <l> <40-character commit> <tag> \"<date words>\" [workers]"; exit 1; }
stop() { echo "STOPPED $L $(date -u +%H:%M): $1" | tee -a $O; exit 1; }
echo "start $L $C $TAG $(date -u +%H:%M)" >> $O
[ "$6" = nobuild ] || bash fork2/release_build4.sh $L $C ${TAG#v} $N >> $O 2>&1
grep -q "^done" <(sed -n "/start $C/,\$p" tb7/gen/res/$L-release.txt) || stop "the build did not finish"
big=$(for g in $Z/open-logic-complete-$L.log $Z/textbooks/*/*-screen-$L.log $Z/textbooks/*/*-print-$L.log; do [ -f $g ] || { echo "no log $g"; continue; }; grep -a -o 'Overfull .hbox ([0-9.]*pt' $g | tr -dc '0-9.\n' | awk -v g=$(basename $g) '$1>10{print g": "$1"pt"}'; done)
[ -z "$big" ] || [ "$7" = looked ] || { echo "$big" >> $O; stop "overflow over 10pt or a missing log: $(echo "$big" | wc -l), look at them first"; }
python -X utf8 -I fork2/rel4.py $L $C $TAG "$DW" >> $O 2>&1 || stop "release notes"
bash tb7/gen/publish_release.sh $L fork2 >> $O 2>&1
gh api repos/KokunoYumeto/$(python -X utf8 -c "import sys; sys.path.insert(0,'.'); sys.dont_write_bytecode=True; import importlib; print(importlib.import_module('lang.$L').REPO)")/releases/tags/$TAG --jq '"\(.assets|length) files \(.target_commitish) draft=\(.draft)"' >> $O 2>&1
tail -1 $O | grep -q "^29 files .* draft=false" || stop "the release is not complete"
python -X utf8 -I fork2/records4.py $L $C $TAG >> $O 2>&1 || { echo "RELEASED $L $TAG $(date -u +%H:%M), but the record was not written" | tee -a $O; exit 1; }
sed -n "/start $L $C/,\$p" $O | grep -q DIFFERENT && { echo "RELEASED $L $TAG $(date -u +%H:%M), but a downloaded file differs: see above" | tee -a $O; exit 1; }
echo "RELEASED $L $TAG $(date -u +%H:%M)" | tee -a $O
