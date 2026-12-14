# SPDX-License-Identifier: MIT
from pathlib import Path
import hashlib,csv,json
src=Path('trees/en');ps=Path('work/locale/ps');vendor=ps/'upstream';orig=Path('trees/ps/upstream')
sha=lambda x:hashlib.sha256(x).hexdigest()
with open('run/records/ps/ps_vendor.tsv','w') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['path','before','accepted','change'])
 for p in sorted(orig.rglob('*')):
  if not p.is_file():continue
  rel=p.relative_to(orig)
  old=p.read_bytes();new=(src/rel).read_bytes()
  if old.replace(b'\r\n',b'\n')!=new.replace(b'\r\n',b'\n'):
   (vendor/rel).write_bytes(new)
   w.writerow([str(rel),sha(old),sha(new),'Accepted English '+str(rel)+' differs after newline normalization'])
