# SPDX-License-Identifier: MIT
"""Append corrections to two evidence labels without changing the first receipt."""
from checks import *
art=d/'hunks'
assert len(read(src/'IMPORTS.tsv'))==734 and len(read(src/'INVENTORY.tsv'))==722
assert len(read(art/'CUMULATIVE.tsv'))==540 and (R/'scripts/ac/eh_ledger.py').is_file()
log('reachable-label','correct the comparison target of c2-ar-classical-reachable','a699128f and ar-classical','records/ar-classical/structure/current/IMPORTS.tsv, INVENTORY.tsv and SUMMARY.json','The original target field carried over the Persian abbreviation. The 734 edges and 722 translated units are in the Classical Arabic inventory. Its contents, edition ID and counts remain unchanged.',kind=auto)
log('net-label','correct the script path in c2-ar-classical-net','2e19d095 to a699128f','records/ar-classical/hunks/CUMULATIVE.tsv, PASSAGE_FILES.tsv and scripts/ac/eh_ledger.py','The program is in scripts/ac. Its 540 net hunks and 551 serial entries are the original comparison. Only the script location was transcribed incorrectly.',kind=auto)
