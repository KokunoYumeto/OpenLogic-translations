#!/bin/bash
# SPDX-License-Identifier: MIT
set -eu
python -B run/scripts/ps_repairs.py
python -B run/scripts/ps/st_audit.py --ps work/locale/ps --out run/records/ps/structure/current
python -B run/scripts/ps/refresh.py
diff -u cp/records/ps/structure/current/IN031.tsv run/records/ps/structure/current/IN031.tsv |head -28
