# SPDX-License-Identifier: MIT
"""Keep an earlier crop reading only when physical page and exact crop bytes match."""
from reader_common import *
import subprocess
def verify(t,text):
 folder=R/'structure/bars'/t
 prior=Path('run/records/superseded/fa-table/observed')/t
 new=read(folder/'DETAILS.tsv');old=read(prior/'INSPECTED.tsv')
 rows=[];review=[]
 for a,b in zip(old,new,strict=True):
  i=a['page']
  assert i==b['page'] and sha(folder/b['file'])==b['image_sha256']
  changed=a['image_sha256']!=b['image_sha256']
  assert changed==(a['verdict']=='finding')==(i=={'complete':'470','debug':'443'}[t])
  if changed:
   assert len(text)>90
   note=text
  else:
   assert a['verdict']=='pass'
   note=a['observation']
  rows.append([i,a['image_sha256'],b['image_sha256'],'read afresh' if changed else 'retained by physical page and crop hash'])
  review.append(i+' '+note)
 dump(folder/'CROP_COMPARISON.tsv','page prior_image_sha256 image_sha256 basis',rows)
 subprocess.run([sys.executable,'-B','run/scripts/fa/inference_bars.py','review',t],text=True,input='\n'.join(review)+'\n',check=True)
if __name__=='__main__':verify(sys.argv[1],sys.stdin.read().strip())
