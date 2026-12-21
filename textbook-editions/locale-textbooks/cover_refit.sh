#!/bin/bash
# cover_refit.sh <lang>... : runs cover_fit.py again (default clearance) for the books listed in each language's COVER_FONTS.tsv
cd /f/olp_lang_20261220/tb7/gen
for l in "$@"; do
  b=$(awk -F'\t' 'NR>1 && $1!="" {print $1}' /f/olp_lang_20261220/tb7/$l/COVER_FONTS.tsv 2>/dev/null | sort -u | paste -sd,)
  [ -z "$b" ] && { echo "$l: nothing to refit"; continue; }
  python -I -X utf8 -B cover_fit.py $l --books $b 2>&1 | grep -v "fits at"
done
