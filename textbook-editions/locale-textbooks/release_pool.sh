#!/bin/bash
# release_pool.sh <queue> <max> <all> : starts the languages of <queue> (lines "<lang> <commit>") with release_one.sh, never more than
# <max> at once, counting every language of <all> (lines "<lang> <commit>") that has started at that commit and is not done, read from
# the result files tb7/gen/res/<lang>-release.txt, so that builds started by another runner count too. Ends when every language of
# <all> is done (with its variants). Fork 1, 22 Dec 2026.
cd /f/olp_lang_20261220
Q=$1; MAX=$2; ALL=$3; G=tb7/gen
done_ok() {   # <lang> <commit>
  local R=$G/res/$1-release.txt V=""
  [ -f $G/variants/$1 ] && V=$(cat $G/variants/$1)
  sed -n "/^start $2/,\$p" $R 2>/dev/null | grep -q "^done" || return 1
  for v in $V; do sed -n "/^start $2/,\$p" $R | grep -q "^variant done $v" || return 1; done
}
active() {
  local n=0 l c
  while read -r l c; do grep -q "^start $c" $G/res/$l-release.txt 2>/dev/null && ! done_ok $l $c && n=$((n+1)); done < $ALL
  echo $n
}
while read -r l c; do
  while [ "$(active)" -ge "$MAX" ]; do sleep 30; done
  echo "$(date -u +%H:%M) starting $l ${c:0:8}"
  bash $G/release_one.sh $l $c < /dev/null > /dev/null 2>&1 &
  sleep 20
done < $Q
while true; do
  all=1; while read -r l c; do done_ok $l $c || all=0; done < $ALL
  [ $all = 1 ] && break; sleep 60
done
wait
echo "all done $(date -u +%H:%M)"
