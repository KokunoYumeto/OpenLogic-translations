# SPDX-License-Identifier: MIT
"""Observe repaired note locations on the intermediate impression and identify the corresponding final page, independently of the registered page review."""
from checks import *
import fitz
pdf=next(Path('acresolved/debug/passes/2').glob('*.pdf'))
root=D/'superseded/ar-classical-terminal/debug/pass2/pilot'
root.mkdir(parents=True,exist_ok=True)
before=D/'superseded/ar-classical-warm/debug/1'
work=[113,114,118,119,210,211]
if 'render'in sys.argv:
 raw=read(before/'SOURCE.tsv')
 info=[]
 with fitz.open(pdf)as doc:
  for n in work:
   im=root/f'{n:04d}.png'
   doc[n-1].get_pixmap(dpi=72,alpha=False).save(im)
   a=raw[n-1]
   assert a['page']==str(n) and a['image_sha256']!=sha(im)
   info.append([n,a['image_sha256'],sha(pdf),im.name,sha(im)])
 write(root/'PILOT.tsv','page first_png second_pdf file second_png',info)
if 'record'in sys.argv:
 notes=[r.split(' ',1) for r in (root/'observations.txt').read_text().splitlines()]
 rows=[]
 for a,(n,text) in zip(read(root/'PILOT.tsv'),notes,strict=True):
  assert a['page']==n and sha(root/a['file'])==a['second_png'] and len(text)>42
  log('pilot-note-'+n,'intermediate diagnostic side note inspection','physical '+n,str((root/a['file']).relative_to(R))+' '+a['second_png'],text)
  rows.append([*a.values(),text,'pass'])
 write(root/'VIEWS.tsv','page first_png second_pdf file second_png observation verdict',rows)
if 'verify'in sys.argv:
 view=read(l/'PAGE_RECORDS_debug.tsv')
 rows=[]
 for a in read(root/'VIEWS.tsv'):
  n=a['page'];v=view[int(n)-1]
  assert v['page']==n and v['verdict']=='pass' and v['image_sha256']==sha(l/'builds/debug/view'/a['file'])
  match=v['image_sha256']==a['second_png']
  why=('The second and linked images agree. ' if match else 'The image changed. See the independent reading. ')+v['observations']
  log('side-note-reprint-'+n,'cross-check margin pilot','physical '+n,'reinspection/MARGIN_PAGES.tsv and PAGE_RECORDS_debug.tsv, image '+v['image_sha256'],why,kind=carry)
  rows.append([n,a['second_png'],v['image_sha256'],match,v['observations']])
 write(d/'structure/reinspection/MARGIN_PAGES.tsv','page second_png final_png identical final_reading',rows)
 print('identical',sum(a[3] for a in rows))
