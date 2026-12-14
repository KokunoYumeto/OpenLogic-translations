# SPDX-License-Identifier: MIT
"""Stream the two original split inputs and verify their parts and reconstructed files before use."""
from pathlib import Path
from inputs import digest,spec,check
import csv,shutil,json
depot=Path('depot')
manifest=depot/'split_toolchain.json'
report=Path('run/records/toolchain/PARTS.tsv')
report.parent.mkdir(exist_ok=True,parents=True)
tmp=report.with_suffix('.pending')
with tmp.open('w') as out:
 w=csv.writer(out,delimiter='\t')
 w.writerow(['file','bytes','sha256','reference','result'])
 w.writerow([manifest.name,manifest.stat().st_size,digest(manifest),'Google Drive split manifest. Part sizes and hashes compared against CP09 inputs','retrieved'])
 earlier={p:(int(n),h) for p,n,h,_ in csv.reader(open('cp/records/INPUTS.tsv'),delimiter='\t')}
 for a in json.loads(manifest.read_text())['files']:
  if not a['name'].startswith("OLP_WHOLE_FINISH_4"): continue
  z=depot/a['name']
  assert spec[z.name]==(a['bytes'],a['sha256'])
  if z.exists() and not any((depot/p['name']).exists() for p in a['parts']):
   assert (z.stat().st_size,digest(z))==spec[z.name]
   import hashlib
   with z.open('rb') as src:
    for p in a['parts']:
     h=hashlib.sha256();n=p['bytes']
     while n:
      b=src.read(min(2**20,n));assert b;h.update(b);n-=len(b)
     assert (p['bytes'],h.hexdigest())==earlier[p['name']]==(p['bytes'],p['sha256'])
     w.writerow([p['name'],p['bytes'],h.hexdigest(),'CP09 records/INPUTS.tsv and 17_OLP_WHOLE_FINISH_7 split manifest','pass'])
    assert not src.read(1)
   continue
  with z.open('wb') as dest:
   for p in a['parts']:
    f=depot/p['name']
    data=(f.stat().st_size,digest(f))
    assert data==earlier[f.name]==(p['bytes'],p['sha256'])
    w.writerow([f.name,*data,'CP09 records/INPUTS.tsv and 17_OLP_WHOLE_FINISH_7 split manifest','pass'])
    with f.open('rb') as src:shutil.copyfileobj(src,dest,2**20)
  check([z])
  for p in a['parts']:(depot/p['name']).unlink()
tmp.replace(report)
