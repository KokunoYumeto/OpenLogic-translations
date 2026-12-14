# SPDX-License-Identifier: MIT
"""Recheck the early review ledgers, including all failed pages of the previous print."""
import sys,csv,fitz,hashlib,json
from pathlib import Path
sys.path.insert(0,'run/scripts')
from events import *
d=D/'ar/comparison'
total=0;reopened=0;ends=0
for t in ('complete','complete_machrek','debug'):
 old=read(Path('cp/records/superseded/ar-tables')/f'PAGE_RECORDS_{t}.tsv')
 prior={int(r['page']) for r in old if r['verdict']!='pass'}
 pages=read(d/f'{t}-first.tsv')
 fresh=[r for r in pages if r['comparison']=='inspect']
 obs=read(d/f'{t}-first-observations.tsv')
 assert len(pages)==len(old) and len(obs)==len(fresh)
 assert prior<={int(r['page']) for r in obs}
 for r,s in zip(fresh,obs,strict=True):
  assert r['native_pdf_sha256']==s['first_pdf_sha256'] and r['page']==s['page'] and r['image_sha256']==s['image_sha256']
  assert s['observations'] and s['verdict']=='pass' and r['image_sha256']==sha(Path('arproofs')/t/'early/view'/('%04d.png'%int(s['page'])))
  add('preview-'+t+'-'+r['page'],'ar','first-pass review, conditional on final image identity',t+' '+r['page'],'records/ar/comparison/'+t+'-first-observations.tsv '+s['image_sha256'],s['observations'],kind=review)
 marks=read(d/f'{t}-first-endings.tsv')
 for s in marks:
  assert s['first_pdf_sha256']==obs[0]['first_pdf_sha256'] and s['observations'] and s['verdict']=='pass'
  add('end-'+t+'-'+s['page']+'-'+s['marker'],'ar','magnified proof ending on first pass',f"{t} page {s['page']}, mark {s['marker']}",'records/ar/comparison/'+t+'-first-endings.tsv '+s['image_sha256'],s['observations'],kind=review)
 add('cover-'+t,'ar','earlier findings reopened',t,'records/ar/comparison/'+t+'-first.tsv and the superseded ar-tables PAGE_RECORDS in CP09',f"All {len(prior)} previously flagged pages of {t} are among {len(obs)} first-pass views. The current mark review has {len(marks)} enlarged images. Final image equality is checked separately.")
 total+=len(obs);reopened+=len(prior);ends+=len(marks)
 print(t,len(prior),len(obs),len(marks))
print('Fresh pages',total,'prior issues',reopened,'magnified',ends)
assert (total,reopened,ends)==(125,85,119)
notes=[]
for n in [599,614]:
 p=D/'ar/detail'/f'intl{n}.png'
 x=next(z for z in read(d/'complete-first-observations.tsv') if int(z['page'])==n)
 notes.append([n,x['first_pdf_sha256'],p.name,sha(p),x['observations'],x['verdict']])
write(D/'ar/detail/IMPLICATIONS.tsv','page first_pdf_sha256 crop crop_sha256 observations verdict',notes)
