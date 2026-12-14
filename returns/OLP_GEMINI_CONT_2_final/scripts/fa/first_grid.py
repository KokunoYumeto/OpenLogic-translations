# SPDX-License-Identifier: MIT
"""Record the short step from the eight-column trial to the first full-scale print."""
from checks import *
for t,p,n in [('complete',3,470),('debug',2,443)]:
 record=d/'table_trials/proof'/t
 first=obj(record/'TEST.json')
 comparison=obj(d/f'toolchain/LAYOUT_{t}_{p}_1.json')
 assert comparison['changed_streams']==[n]
 assert first['pdf_sha256']==comparison['reprint_sha256'] and first['physical_rows_match'] and first['physical_header_matches']
 assert sha(record/'TABLE.png')==first['crop_sha256']
 assert comparison['auxiliary_files']==comparison['matching_auxiliary_files']
 log('trial-full-'+t,'first print of corrected valuation grid',t+' p. '+str(n),'records/fa/table_trials/proof/'+t+'/TEST.json, crop '+first['crop_sha256'],f"Of {comparison['pages']} native {t} page streams, only {n} changed. Its eight columns follow the source from left to right. The inner arrow sits between its arguments. Each resulting symbol and all 72 values agree with the coordinate test. All {comparison['auxiliary_files']} auxiliary files match.")
