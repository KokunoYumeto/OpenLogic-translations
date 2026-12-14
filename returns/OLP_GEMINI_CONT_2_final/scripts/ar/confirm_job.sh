#!/bin/bash
# SPDX-License-Identifier: MIT
# Run after the first cohort of LuaLaTeX jobs. Verify a successful FDB row and require a stable incremental run.
set -euo pipefail
base="$PWD"
case "$1" in
 complete) main=open-logic-complete;;
 complete_machrek) main=open-logic-complete-machrek;;
 debug) main=open-logic-debug;;
 *) exit 2;;
esac
out="$base/ar_temp/shell/$1"
mkdir -p "$out"
source runtime/work/tex-env.sh
export TEXMFCACHE=tex-cache PYTHON=python PYTHONDONTWRITEBYTECODE=1 max_print_line=10000
cd "arbuilds/$1/locale/ar"
job="$main-ar"
grep -E '^\["(lualatex"|bibtex ).* 0$' "$job.fdb_latexmk" >"$out/FINISHED.tsv"
test "$(wc -l <"$out/FINISHED.tsv")" = 2
sha256sum "$job".{pdf,log,fls,aux,bbl,toc} > "$out/PRE.sha256"
latexmk -e '$max_repeat=10' -interaction=nonstopmode -halt-on-error "$main.tex" > "$out/verify.log" 2>&1
grep -E 'All targets .*up-to-date|Nothing to do' "$out/verify.log"
sha256sum -c "$out/PRE.sha256"
if [[ "$1" != debug ]];then
 python tools/update_coverage.py --upstream ../.. --audit "$job" --out ../../COVERAGE_AUDIT.json
fi
