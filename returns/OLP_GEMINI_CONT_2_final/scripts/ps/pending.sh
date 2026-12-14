#!/bin/bash
# SPDX-License-Identifier: MIT
# Only the exact last XDV from the approved pass may be used for the parallel render.
set -eu
source runtime/work/tex-env.sh
t=$1
while ! grep -q "Run number 1 of rule 'xdvipdfmx'" psreaders/$t/console; do
 if grep -q -e '^!' -e 'Errors, so I did not complete' psreaders/$t/console; then exit 3; fi
 sleep 3
done
bash run/scripts/measure.sh "Pashto $t 72 dpi review renders from final XDV"
python -B run/scripts/ps/view_source.py "$t" > "psreaders/$t/plain-notes"
echo "$t review ready"
while ! grep -q 'Latexmk: All targets' psreaders/$t/console; do
 if grep -q -e '^!' -e 'Errors, so I did not complete' -e 'AssertionError' psreaders/$t/console; then exit 3; fi
 sleep 3
done
bash run/scripts/measure.sh "Pashto $t linked PDF re-render plus page health"
python -B run/scripts/ps/pages.py "$t"
python -B run/scripts/ps/view_source.py verify "$t"
