#!/bin/bash
# SPDX-License-Identifier: MIT
# One Lua cache and one copy of the locale files per process and target.
set -euo pipefail
base="$PWD"
job="$1"
case "$job" in
 complete|debug) root="${BUILD_ROOT:-acresolved}" ;;
 *) root="${BUILD_ROOT:-acresolved}" ;;
esac
case "$job" in
 complete|debug) main="open-logic-$job"; cwd=.; mode=() ;;
 sets|basics) main="$job"; cwd=content/sets-functions-relations/sets; mode=(-lualatex) ;;
 *) exit 2 ;;
esac
[[ "$root" =~ ^ac[-_a-zA-Z0-9]+$ ]]
bash run/scripts/resources.sh "Classical Arabic LuaLaTeX $root $job"
dest="$base/$root/$job"
mkdir -p "$base/$root"
mkdir "$dest"
mkdir -p "$dest"/locale/ar-classical
source runtime/work/tex-env.sh
export PYTHONDONTWRITEBYTECODE=1 PYTHON=python max_print_line=10000
for d in trees/en/*; do
 if [[ ${d##*/} != locale ]]; then ln -s "$base/$d" "$dest/"; fi
done
(cd work/locale/ar-classical && tar -cf - content fonts include photocredits tools open-logic-*.sty open-logic-*.tex open-logic-*.lua latexmkrc COVERAGE.json) |
 tar -C "$dest/locale/ar-classical" -xf -
python -B run/scripts/ac/build_lua.py "$dest/locale/ar-classical" > "$dest/admissions"
cd "$dest/locale/ar-classical"
find . -type f -print0 |sort -z |xargs -0 sha256sum > "$dest/build-input.tsv"
python tools/update_coverage.py --upstream ../.. > "$dest/preflight" 2>&1
sha256sum COVERAGE.json open-logic-coverage.sty open-logic-coverage-map.tex > "$dest/coverage-input.sha256"
cd "$cwd"
python "$base/run/scripts/revision.py" .
mkdir tex-cache
cp -a "$TEXMFCACHE/luatex-cache" tex-cache/
export TEXMFCACHE=tex-cache
if [[ -n "${WARM:-}" ]];then
 [[ "$WARM" =~ ^ac[-_a-zA-Z0-9]+$ ]]
 for ext in aux bbl toc out pcr prb thm; do
  f="$main-ar-classical.$ext"
  seed="$base/$WARM/$job/locale/ar-classical/$cwd/$f"
  if [[ -s "$seed" ]];then cp "$seed" ./; sha256sum "$f" >>"$dest/starting-aux.sha256";fi
 done
fi
python -u "$base/run/scripts/ac/build_watch.py" "$dest" "$main-ar-classical" latexmk -g -e '$max_repeat=10' -interaction=nonstopmode -halt-on-error "${mode[@]}" "$main.tex"
test -s "$main-ar-classical.pdf"
test -s "$main-ar-classical.log"
test -s "$main-ar-classical.fls"
if [[ "$job" == complete ]];then
 python tools/update_coverage.py --upstream ../.. --audit "$main-ar-classical" --out "$dest/COVERAGE_AUDIT.json"
fi
touch "$dest/CONVERGED"
