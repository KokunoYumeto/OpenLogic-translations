#!/bin/bash
# release2.sh <repo> <commit> <tag> <notes.md> <title> <file>... : checks that main of KokunoYumeto/<repo> is <commit> and that the first
# page of every PDF given names the commit (the cover excepted: its name contains "cover"), makes the release with all the files as the
# latest, then downloads each file back and compares it
set -e; cd /f/olp_lang_20261220; R=KokunoYumeto/$1; S=$2; T=$3; N=$4; TT=$5; shift 5
[ "$(gh api repos/$R/git/ref/heads/main --jq .object.sha)" = "$S" ] || { echo "main of $R is not $S"; exit 1; }
for f in "$@"; do case "$f" in *cover*|*.png) ;; *.pdf) python -X utf8 -B - "$f" "${S:0:9}" <<'PY'
import sys,fitz
d=fitz.open(sys.argv[1]); hit=[i for i in range(min(8,len(d))) if sys.argv[2] in d[i].get_text()]
assert hit,('no page among the first eight names the commit',sys.argv[1]); print(sys.argv[1].split('/')[-1],len(d),'pages; commit on page',hit[0]+1)
PY
;; esac; done
gh release create "$T" --repo "$R" --target "$S" --title "$TT" --notes-file "$N" --latest "$@"
mkdir -p rel/back; for f in "$@"; do b=$(basename "$f"); for k in 1 2 3 4 5 6 7 8; do c=$(curl -sL -o rel/back/$b -w '%{http_code}' https://github.com/$R/releases/download/$T/$b); [ "$c" = 200 ] && break; sleep 10; done
echo "$b download $c $(cmp -s rel/back/$b "$f" && echo same file || echo DIFFERENT)"; rm -f rel/back/$b; done; date -u
