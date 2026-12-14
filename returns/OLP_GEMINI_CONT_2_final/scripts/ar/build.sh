#!/bin/bash
# SPDX-License-Identifier: MIT
# Run from workspace root. Each target has its own TeX inputs, auxiliary files and Lua cache.
set -euo pipefail
base="$PWD"
case "$1" in
 complete) t=complete; main=open-logic-complete ;;
 complete_machrek|machrek|complete-machrek) t=complete_machrek; main=open-logic-complete-machrek ;;
 debug) t=debug; main=open-logic-debug ;;
 *) echo "Usage: bash run/scripts/ar/build.sh {complete|complete_machrek|debug}" >&2; exit 2 ;;
esac
root=${BUILD_ROOT:-arbuilds}
if [[ $root != /* ]]; then root="$base/$root"; fi
where="$root/$t"
if [[ "${AR_FONT_PROBE:-}" == 1 ]]; then
 [[ "$(realpath -m "$where")" == "$base"/ar_temp/* ]] || exit 2
else
 bash run/scripts/resources.sh "Arabic LuaLaTeX $t"
fi
mkdir -p "$root"
mkdir "$where" || { echo "Use an empty target directory. Existing evidence is retained." >&2; exit 2; }
mkdir -p "$where/locale/ar" "$where/locale/ar/tex-cache"
source runtime/work/tex-env.sh
# Keep the restored font directory database but isolate Lua's writable per-target tables.
cp -a "$TEXMFCACHE/luatex-cache" "$where/locale/ar/tex-cache/"
export TEXMFCACHE=tex-cache PYTHON=python PYTHONDONTWRITEBYTECODE=1 max_print_line=10000
for d in trees/en/*; do
 if [[ ${d##*/} != locale ]]; then ln -s "$base/$d" "$where/"; fi
done
(cd work/locale/ar && tar -cf - content fonts include photocredits tools open-logic-*.sty open-logic-*.tex open-logic-*.lua latexmkrc COVERAGE.json) |
 tar -C "$where/locale/ar" -xf -
cd "$where/locale/ar"
find . -type f -not -path "./tex-cache/*" -print0 |sort -z |xargs -0 sha256sum > ../../build-input.tsv
python "$base/run/scripts/revision.py" .
python tools/update_coverage.py --upstream ../.. >../../preflight 2>&1
sha256sum COVERAGE.json open-logic-coverage.sty open-logic-coverage-map.tex > ../../coverage-input.sha256
if [[ "${AR_FONT_PROBE:-}" == 1 ]]; then
 # Compile a font-only sample under the target preamble. No body, import or book build.
 python - "$main" <<'PY'
from pathlib import Path
import sys
main=sys.argv[1]
prefix=''
if main.endswith('machrek'):
 prefix=Path(main+'.tex').read_text().split(r'\input{open-logic-complete.tex}')[0]
 main='open-logic-complete'
pre=Path(main+'.tex').read_text().split(r'\begin{document}')[0]
Path('ar-fontprobe.tex').write_text(prefix+pre+r'''\begin{document}
نص \textbf{مثال} \textsf{نموذج} \texttt{abc} $!A \land !B$ $x_2^{123}$.
\foreignlanguage{english}{Sample \textsf{sample} \texttt{sample}.}
\end{document}
''')
PY
 main=ar-fontprobe
fi
job="$main-ar"
if [[ -n "${WARM_PASS:-}" ]]; then
 # Only derived auxiliary inputs from the same target. No prior log, PDF or recorder.
 aux="$base/ar_temp/pass$WARM_PASS/$t"
 exts=(aux toc bbl)
 if [[ "$WARM_PASS" == Trees ]]; then
  exts+=(out pcr thm)
  if [[ "$t" != debug ]]; then exts+=(prb); fi
 fi
 for ext in "${exts[@]}";do
  test -s "$aux/$job.$ext"
  cp "$aux/$job.$ext" ./
  sha256sum "$job.$ext" >> ../../starting-aux.sha256
 done
fi
if [[ "${TRIAL:-}" == 1 ]]; then
 # Same credit hook as latexmkrc, single diagnostic pass.
 lualatex -recorder -interaction=nonstopmode -halt-on-error -jobname="$job" \
 '\AddToHook{begindocument/before}[olp-credit-field-loader]{\input{\olpath/locale/\ollangid/open-logic-credit-field-direction.sty}}\input{'"$main.tex"'}' >../../console 2>&1
else
 latexmk -g -e '$max_repeat=10' -interaction=nonstopmode -halt-on-error "$main.tex" >../../console 2>&1
fi
test -s "$job.pdf"
test -s "$job.log"
test -s "$job.fls"
if [[ "$t" != debug && "$main" != ar-fontprobe ]]; then
 python tools/update_coverage.py --upstream ../.. --audit "$job" --out ../../COVERAGE_AUDIT.json
fi
