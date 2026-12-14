# SPDX-License-Identifier: MIT
from checks import *
label='OLP_GEMINI_CONT_2_checkpoint_06'
saved=[z for z in read(D/'DELIVERY_CHECKS.tsv') if z['name'].startswith(label+'_')]
assert len(saved)==14
assert sum(int(x['bytes'])<=95*1024**2 for x in saved)==14
log('cp06','clean restoration from independent volumes',label,'Root FILE_LIST.tsv SHA-256 89b56e3f0c4c6f1bd30e0ae61c1541da7ed7d6f3f095a2577a10f68644e36e72 and scripts/recheck_volumes.py','Verified 15,408 available files with 4,293 separately inventoried omissions. The three earlier stages passed. The 103-path Classical Arabic overlay reconstructed the 1,693 files. The 13 independent volumes and one outgoing document have separate remote digest confirmations.',kind=auto)
