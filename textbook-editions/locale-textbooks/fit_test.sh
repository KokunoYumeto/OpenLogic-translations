#!/bin/bash
# fit_test.sh <lang> <dir relative to z/OpenLogic/locale/<lang>> <driver without .tex> <engine pdflatex|xelatex|lualatex>
# One TeX pass of a driver under a test job name (fittest-<driver>-<lang>), then: exit code, errors, lines over 2pt, the widest,
# and how often each fitting part acted. Fork 1, 21 Dec 2026 (the margin fix, tb7/FORK1_STATE_20261221_1900.md).
l=$1; d=$2; drv=$3; eng=$4
cd /f/olp_lang_20261220/z/OpenLogic/locale/$l/$d || exit 9
job=fittest-$drv-$l
case $eng in pdflatex) o=-draftmode;; xelatex) o=-no-pdf;; lualatex) o=--draftmode;; esac
[ -n "$KEEPAUX" ] || rm -f $job.aux $job.toc
timeout 1800 $eng -interaction=nonstopmode $o -jobname=$job $drv.tex > /dev/null 2>&1; e=$?
python -I -X utf8 -B - "$job.log" "$l $drv" $e <<'PY' | tee -a /f/olp_lang_20261220/tb7/fittest/RESULTS.txt
import re, sys
t = open(sys.argv[1], encoding='utf-8', errors='replace').read()
v = [float(x) for x in re.findall(r'Overfull \\[hv]box \(([\d.]+)pt too', t)]; b = [x for x in v if x > 2]
acts = {k: t.count(k) for k in ['title set smaller', 'running head scaled', 'display scaled', 'proof tree scaled', 'multline gap']}
pages = (re.findall(r'\((\d+) pages', t) or re.findall(r'\[(\d+)\]', t) or ['?'])[-1]
print('%-22s exit %s errors %d over2pt %d max %.0f pages %s | %s | linkwarn %d' % (sys.argv[2], sys.argv[3], len(re.findall(r'^! .*\n(?:.*\n){0,8}?l\.\d+', t, re.M)),
      len(b), max(b) if b else 0, pages, ' '.join('%s=%d' % (k.split()[0], n) for k, n in acts.items()), t.count('link texts are left')))
PY
