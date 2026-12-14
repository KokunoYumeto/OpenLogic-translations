# SPDX-License-Identifier: MIT
"""Compare each earlier thumbprint with the corresponding new Pashto page."""
from ps_complete_modal import M,D,pages,read,write,digest,sha
import sys,fitz
job=sys.argv[1]
before=read(M/f'{job}-before.tsv')
after=M/f'{job}-after.pdf'
h=digest(after)
meta=read(M/f'{job}-after.tsv')[0]
assert h==meta['pdf_sha256']
different=[]
pairs=[]
with fitz.open(after) as d:
 for r,p in zip(before,d,strict=True):
  n=p.number+1
  assert n==int(r['page'])
  pix=p.get_pixmap(dpi=72)
  png=sha(pix.tobytes('png'))
  if png!=r['image_sha256']:different.append(n)
  pairs.append([n,meta['xdv_sha256'],h,png,'different' if png!=r['image_sha256'] else 'same'])
print(job,len(pairs),'pages, changed',different)
assert different==pages[job]
write(M/f'{job}-preview.tsv','page xdv_sha256 preview_pdf_sha256 image_sha256 comparison',pairs)
