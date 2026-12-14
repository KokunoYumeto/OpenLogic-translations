# SPDX-License-Identifier: MIT
"""Retain observations on the viewed preview and require exact identity to transfer to the final linked PDF."""
from edits import *
from pages import pdfpaths
from arrow_views import old
import subprocess
def preview(t):
 p,b,d=pdfpaths(t);ph=digest(b/'review-copy.pdf')
 assert ph==json.loads((d/'RENDER_INPUT.json').read_text())['plain_pdf_sha256']
 log=read(d/'PLAIN_RENDER.tsv');earlier=read(old/'builds'/t/'PAGE_HEALTH.tsv')
 rows=[];changed=[]
 for i,(a,r)in enumerate(zip(log,earlier,strict=True),1):
  assert ph==a['plain_pdf_sha256'] and a['image_sha256']==digest(d/f'view/{i:04d}.png') and int(a['page'])==int(r['page'])==i
  if a['image_sha256']!=r['image_sha256']:changed.append(i)
 print(t,len(log),'compared','new renders',changed)
 for line in sys.stdin:
  if not line.strip():continue
  n,note=line.strip().split(maxsplit=1);n=int(n)
  assert n in changed and len(note)>24
  rows.append([t,ph,n,log[n-1]['image_sha256'],note,'pass'])
 assert [x[2]for x in rows]==changed
 dump(D/'arrow_input'/(t+'_PREVIEW.tsv'),'target plain_pdf_sha256 page image_sha256 observations verdict'.split(),rows)
def rebind(t):
 p,b,d=pdfpaths(t)
 v=read(D/'arrow_input'/(t+'_PREVIEW.tsv'));idx=read(D/'comparison'/(t+'.tsv'))
 lines=[]
 for r in v:
  n=int(r['page']);a=idx[n-1]
  assert a['image_sha256']==r['image_sha256']==digest(d/f'view/{n:04d}.png')
  assert a['new_pdf_sha256']==digest(d/p.name)
  lines.append(str(n)+' '+r['observations'])
 subprocess.run([sys.executable,'-B','run/scripts/ps/arrow_views.py','review',t,'first'],input='\n'.join(lines),text=True,check=True)
 from collect_views import collect
 collect(t)
if __name__=='__main__':
 (preview if sys.argv[1]=='preview' else rebind)(sys.argv[2])
