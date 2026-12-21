#!/bin/bash
# prep_pub.sh <lang> <repo> [repo_lists2 options] : the six books into the language's mirror min/<lang>, up to pub.py's dry run.
# Checks that the mirror's README, INDEX and config are GitHub's (or shows how they differ), puts the fitted SLC cover sizes into the
# SLC drivers, regenerates the books, writes the README and INDEX entries, copies the six book folders into the mirror, and runs
# pub.py without --go on the whole mirror: pub.py commits only the files whose content differs from GitHub's.
L=$1; R=$2; shift 2
F=/f/olp_lang_20261220; G=$F/tb7/gen; M=$F/min/$L
H=$(gh api repos/KokunoYumeto/$R/git/ref/heads/main --jq .object.sha); echo "head $H"
for f in README.md INDEX.md open-logic-config.sty; do
  gh api "repos/KokunoYumeto/$R/contents/$f?ref=$H" --jq .content | base64 -d > $G/ghcheck/${L}_$f
  cmp -s $G/ghcheck/${L}_$f $M/$f && echo "$f: mirror = GitHub" || echo "$f: mirror differs: $(diff $G/ghcheck/${L}_$f $M/$f | grep -c '^[<>]') lines"
done
for b in boxes-and-diamonds incompleteness-computability intermediate-logic sequents-proofs-types set-theory what-if; do
  [ -d $M/textbooks/$b ] && echo "NOTE: $b already in the mirror"; done
cd $G && python -I -X utf8 -B apply_slc_covers.py $L
python -I -X utf8 -B make_textbooks.py $L $M --out $G/out/$L 2>&1 | head -1
rm -rf stage/$L && python -I -X utf8 -B repo_lists2.py $L KokunoYumeto/$R "$@" 2>&1 | tail -1
cp stage/$L/README.md stage/$L/INDEX.md $M/
for b in boxes-and-diamonds incompleteness-computability intermediate-logic sequents-proofs-types set-theory what-if; do
  rm -rf $M/textbooks/$b; cp -r out/$L/textbooks/$b $M/textbooks/; done
cd $F && python -I -X utf8 -B pub.py KokunoYumeto/$R main ${H:0:9} min/$L tb7/gen/stage/${L}_msg.txt 2>&1 | tail -3 | sed 's/textbooks\/[a-z-]*\/[^,]*, //g' | cut -c1-400
