#!/bin/bash
# prep4.sh <lang> <repo> : after the last change of a language's texts: min/<lang> anew (chapters, config, SLC, the six books, README and INDEX
# with the six), then check_min4.py. The texts come from fork2/work/<lang>, fork2/slc/<lang>, tb7/<lang>, lang/<lang>.py. Nothing is sent.
# Fork 2, Claude Opus 5.6 at effort max, 22 Dec 2026
L=$1; REPO=$2; cd /f/olp_lang_20261220
python -X utf8 -I -B fork2/terms_sync.py $L --go 2>&1 | grep rows   # TERMS.tsv with the words the edition uses now
python -X utf8 -I -B fork2/mkloc4.py $L 2>&1 | tail -3
python -X utf8 -I -B fork2/make_books4.py $L 2>&1 | tail -6
(cd tb7/gen && rm -rf stage/$L && python -I -X utf8 -B repo_lists2.py $L KokunoYumeto/$REPO 2>&1 | tail -3) && cp tb7/gen/stage/$L/README.md tb7/gen/stage/$L/INDEX.md min/$L/
python -X utf8 -I -B fork2/check_min4.py $L $REPO
