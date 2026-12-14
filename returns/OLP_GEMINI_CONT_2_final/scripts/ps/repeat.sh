#!/bin/bash
# SPDX-License-Identifier: MIT
# Rerun after reaching latexmk's initial repeat cap. The document and compiler options stay fixed.
set -eu
t=$1
bash run/scripts/measure.sh "Pashto continuation after reference pass limit, $t"
source runtime/work/tex-env.sh
export PYTHON=python max_print_line=10000
cd psreaders/"$t"/locale/ps
mv ../../console ../../pass-history
latexmk -g -e '$max_repeat=10' -xelatex -interaction=nonstopmode -halt-on-error "open-logic-$t" > ../../console 2>&1
