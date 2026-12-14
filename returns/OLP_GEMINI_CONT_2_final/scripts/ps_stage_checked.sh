#!/bin/bash
# SPDX-License-Identifier: MIT
set -euo pipefail
bash run/scripts/resources.sh 'Pashto offline stage after both final readers'
python -B run/scripts/ps_debug_delta.py verify complete
python -B run/scripts/ps_debug_delta.py verify debug
python -B run/scripts/ps_first_findings.py final
python -B run/scripts/ps_final_records.py book/debug
python -B run/scripts/ps/stage_ps.py --check
python -B run/scripts/ps/stage_ps.py stage
python -B run/scripts/ps/dossier.py
python -B run/scripts/ps/poststage.py
python -B run/scripts/c2_ledger.py release/ps
python -B run/scripts/ps_stage_events.py
