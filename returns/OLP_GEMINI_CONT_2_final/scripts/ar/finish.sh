#!/bin/bash
# SPDX-License-Identifier: MIT
# Run once all linked builds, comparison ledgers and inspection records exist.
set -euo pipefail
export BUILD_ROOT=arproofs PYTHONDONTWRITEBYTECODE=1
bash run/scripts/resources.sh 'Arabic stage readiness and all production checks'
python -B run/scripts/ar/st_binding.py
python -B run/scripts/ar/credits.py --verify
python -B run/scripts/ar/destinations.py debug
python -B run/scripts/ar/production_receipts.py sets basics complete complete_machrek debug
python -B run/scripts/ar/position_receipts.py complete complete_machrek debug
python -B run/scripts/ar_proposals.py --verify
python -B run/scripts/ar_remediation_review.py --refresh-inputs
python -B run/scripts/ar/stage_ar.py --check
python -B run/scripts/ar/stage_ar.py stage
python -B run/scripts/ar/dossier.py
bash run/scripts/resources.sh 'Arabic independent poststage, archive replay and shared card validation'
python -B run/scripts/ar_remediation_review.py &
review=$!
python -B run/scripts/ar/poststage.py >ar_temp/poststage.json
wait "$review"
cp ar_temp/poststage.json run/records/ar/POSTSTAGE.json
python -B run/scripts/c2_ar.py finish
python -B run/scripts/events.py initial
python -B run/scripts/check_log.py
