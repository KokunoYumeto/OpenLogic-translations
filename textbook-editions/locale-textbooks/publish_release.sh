#!/bin/bash
# publish_release.sh <lang> [set] : the release of rel/<set>_releases.tsv (set: tb7 by default; fit for the margin fitting)'s row for <lang>, after checking its build (res/<lang>-release.txt
# since "start <commit>": every exit 0, no undefined references, all 7 cover images) and its covers (cover_check.py: all OK)
L=$1; S=${2:-tb7}; F=/f/olp_lang_20261220; G=$F/tb7/gen
IFS=$'\t' read -r lang repo commit tag title prev < <(awk -F'\t' -v l=$L '$1==l' $F/rel/${S}_releases.tsv)
[ -z "$commit" ] && { echo "no row for $L"; exit 1; }
R=$(sed -n "/start $commit/,\$p" $G/res/$L-release.txt)
bad=$(echo "$R" | grep -E "exit=[1-9]|undefined=[1-9]|^z .* exit [1-9]|^zv .* exit [1-9]")
# script or notation versions (variants/<lang>: one name a line, e.g. naskh for Punjabi): variant_build.sh after release_build.sh
VARS=$(cat $G/variants/$L 2>/dev/null)
for V in $VARS; do grep -q "^variant done $V" <<< "$R" || { echo "$L: variant $V not built"; exit 1; }; done
pngs=$(echo "$R" | grep -c "^png ")
grep -q "^done" <<< "$R" || { echo "$L: build not done"; exit 1; }
[ -n "$bad" ] && { echo "$L: build problems:"; echo "$bad"; exit 1; }
[ "$pngs" = 7 ] || { echo "$L: $pngs cover images"; exit 1; }
Z=$F/z/OpenLogic/locale/$L
VCOV=""; for V in $VARS; do VCOV="$VCOV $(ls $Z/textbooks/*/*-screen-$V-$L.pdf $Z/textbooks/*/*-print-cover-$V-$L.pdf)"; done
cov=$(python -I -X utf8 -B $G/cover_check.py $Z/textbooks/*/*-screen-$L.pdf $Z/textbooks/*/*-print-cover-$L.pdf $VCOV 2>&1 | grep -v "^OK")
[ -n "$cov" ] && { echo "$L: covers:"; echo "$cov"; exit 1; }
FILES="$Z/open-logic-complete-$L.pdf"
for bp in sets-logic-computation:slc incompleteness-computability:ic boxes-and-diamonds:bd set-theory:settheory intermediate-logic:il what-if:wi sequents-proofs-types:spt; do
  d=${bp%%:*}; p=${bp##*:}; FILES="$FILES $Z/textbooks/$d/$p-screen-$L.pdf $Z/textbooks/$d/$p-print-$L.pdf $Z/textbooks/$d/$p-print-cover-$L.pdf $Z/textbooks/$d/$p-$L.png"
  for V in $VARS; do FILES="$FILES $Z/textbooks/$d/$p-screen-$V-$L.pdf $Z/textbooks/$d/$p-print-$V-$L.pdf $Z/textbooks/$d/$p-print-cover-$V-$L.pdf"; done; done
for V in $VARS; do FILES="$FILES $Z/open-logic-complete-$V-$L.pdf"; done
echo "$L: build and covers OK; releasing $tag at ${commit:0:8}"
bash $F/release2.sh $repo $commit $tag rel/${L}_rel_${S}.md "$title" $FILES 2>&1 | grep -v "same file\|commit on page" | tail -4
