#!/bin/bash
# SPDX-License-Identifier: MIT
# Run after comparison and all current inspection datasets have been written.
# Observations are supplied separately by the reviewers for each profile.
set -euo pipefail
t=$1
export BUILD_ROOT=arproofs OPENBLAS_NUM_THREADS=1
if [ "$t" = debug ];then python -B run/scripts/ar_debug_enlargements.py final; fi
python -B run/scripts/ar_reader_receipts.py archive "$t"
python -B run/scripts/ar_reader_details.py endings "$t"
python -B run/scripts/ar_reader_details.py warnings "$t"
python -B run/scripts/ar_reader_details.py table "$t"
python -B run/scripts/ar_reader.py record "$t"
