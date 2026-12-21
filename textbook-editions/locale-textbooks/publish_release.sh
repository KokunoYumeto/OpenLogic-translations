#!/bin/bash
# publish_release.sh <lang> : the release of rel/tb7_releases.tsv's row for <lang>, after checking its build (res/<lang>-release.txt
# since "start <commit>": every exit 0, no undefined references, all 7 cover images) and its covers (cover_check.py: all OK)
L=$1; F=/f/olp_lang_20261220; G=$F/tb7/gen
IFS=$'\t' read -r lang repo commit tag title prev < <(awk -F'\t' -v l=$L '$1==l' $F/rel/tb7_releases.tsv)
[ -z "$commit" ] && { echo "no row for $L"; exit 1; }
R=$(sed -n "/start $commit/,\$p" $G/res/$L-release.txt)
bad=$(echo "$R" | grep -E "exit=[1-9]|undefined=[1-9]|^z .* exit [1-9]")
pngs=$(echo "$R" | grep -c "^png ")
grep -q "^done" <<< "$R" || { echo "$L: build not done"; exit 1; }
[ -n "$bad" ] && { echo "$L: build problems:"; echo "$bad"; exit 1; }
[ "$pngs" = 7 ] || { echo "$L: $pngs cover images"; exit 1; }
Z=$F/z/OpenLogic/locale/$L
cov=$(python -I -X utf8 -B $G/cover_check.py $Z/textbooks/*/*-screen-$L.pdf $Z/textbooks/*/*-print-cover-$L.pdf 2>&1 | grep -v "^OK")
[ -n "$cov" ] && { echo "$L: covers:"; echo "$cov"; exit 1; }
FILES="$Z/open-logic-complete-$L.pdf"
for bp in sets-logic-computation:slc incompleteness-computability:ic boxes-and-diamonds:bd set-theory:settheory intermediate-logic:il what-if:wi sequents-proofs-types:spt; do
  d=${bp%%:*}; p=${bp##*:}; FILES="$FILES $Z/textbooks/$d/$p-screen-$L.pdf $Z/textbooks/$d/$p-print-$L.pdf $Z/textbooks/$d/$p-print-cover-$L.pdf $Z/textbooks/$d/$p-$L.png"; done
echo "$L: build and covers OK; releasing $tag at ${commit:0:8}"
bash $F/release2.sh $repo $commit $tag rel/${L}_rel_tb7.md "$title" $FILES 2>&1 | grep -v "same file\|commit on page" | tail -4
