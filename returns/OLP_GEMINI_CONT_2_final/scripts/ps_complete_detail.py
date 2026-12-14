# SPDX-License-Identifier: MIT
"""Bind selected sheets and two enlarged proof details to the final images."""
import shutil,fitz
from events import *
l=R/'releases/ps'
b=l/'builds/complete'
p=D/'ps/complete'
a=Path('psreaders/complete')
g=obj(b/'GATES.json')
if not (a/'review-copy.pdf').is_file():a=Path('psfirst/complete')
e=a/"builds/complete"
assert sha(a/'review-copy.pdf')==read((p if (p/'EARLY_VIEWS.tsv').exists() else D/'superseded/ps-first/records/complete')/'EARLY_VIEWS.tsv')[0]['preview_pdf_sha256']
for f in read(b/'SHEETS.tsv'):
 assert sha(b/'sheets'/f['sheet'])==f['sha256']
 if not any(int(f['first_page'])<=k<=int(f['last_page']) for k in (599,602,604)):assert sha(e/'sheets'/f['sheet'])==f['sha256']
shutil.copyfile(e/'selected.jpg',p/'selected.jpg')
y=D/'superseded/ps'
y.mkdir(parents=True,exist_ok=True)
shutil.copyfile(a/'review-copy.pdf',y/'unlinked-complete.pdf')
w=[]
with fitz.open(b/g['pdf']) as doc:
 for n in (705,723):
  arrows=[r for r in read(b/'ITEM_ARROWS.tsv') if int(r['page'])==n]
  assert len(arrows)==(5 if n==705 else 2)
  for r in arrows:assert r['pdf_sha256']==g['pdf_sha256'] and r['verdict']=='pass'
  ys=[float(r['baseline_pt']) for r in arrows]
  q=p/f'implications-{n}.png'
  doc[n-1].get_pixmap(dpi=190,clip=fitz.Rect(190,min(ys)-34,557,max(ys)+32)).save(q)
  w.append([n,len(ys),g['pdf_sha256'],sha(b/f'view/{n:04d}.png'),q.name,sha(q)])
write(p/'IMPLICATIONS.tsv','page implications pdf_sha256 image_sha256 crop sha256',w)
