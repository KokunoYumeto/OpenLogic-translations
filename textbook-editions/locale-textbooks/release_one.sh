#!/bin/bash
# release_one.sh <lang> <commit> : one language's release build (release_build.sh), with a start line in its result file; skipped
# when that file already shows this commit's start line followed by "done". For a pool: ... | xargs -P 5 -L 1 bash release_one.sh
# A language with tb7/gen/variants/<lang> (e.g. pnb: naskh) also gets those versions, and is done only when they are.
# Fork 1, 21 Dec 2026.
cd /f/olp_lang_20261220
R=tb7/gen/res/$1-release.txt
V=""; [ -f tb7/gen/variants/$1 ] && V=$(cat tb7/gen/variants/$1)   # script or notation versions built after the release (variant_build.sh)
ok() { sed -n "/start $2/,\$p" $R | grep -q "^done" || return 1; for v in $V; do sed -n "/start $2/,\$p" $R | grep -q "^variant done $v" || return 1; done; }
if grep -q "start $2" $R 2>/dev/null && ok; then echo "$1 already built"; exit 0; fi
echo "start $2 $(date -u +%H:%M)" >> $R
if [ $1 = fr ]; then SRC=/f/olp_lang_20261220/fr/full2 bash tb7/gen/release_build.sh $1 $2 2026-12-21; else bash tb7/gen/release_build.sh $1 $2 2026-12-21; fi > /dev/null 2>&1
for v in $V; do bash tb7/gen/variant_build.sh $1 $v > /dev/null 2>&1; done
echo "$1 finished $(date -u +%H:%M)"
