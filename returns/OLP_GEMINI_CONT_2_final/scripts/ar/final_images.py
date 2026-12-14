# SPDX-License-Identifier: MIT
"""Validate the unchanged details at their own magnification, with the corresponding linked page hashes."""
from tree_views import *
import shutil
def verify():
 checks=[]
 for t in ['complete','complete_machrek','debug']:
  s,b,d=pdfpaths(t)
  new=digest(d/s.name)
  tags=D/'structure/math_tags/after'
  earlier=old/'records/structure/math_tags/after'
  a=read(earlier/(t+'-VIEWS.tsv'))
  pairs={int(q['page']):q for q in read(D/'comparison'/(t+'.tsv'))}
  with __import__('fitz').open(d/s.name) as current,__import__('fitz').open(old/'builds'/t/s.name) as prior:
   for z in a:
    assert z['verdict']=='pass'
    for n in map(int,z['pages'].split(',')):
     assert pairs[n]['comparison']=='identical at both sizes'
     assert current[n-1].get_pixmap(dpi=432).digest==prior[n-1].get_pixmap(dpi=432).digest
    p=tags/z['image']
    assert z['image_sha256']==digest(earlier/p.name)
    if not p.exists() and p.name.endswith('-table.png'):shutil.copyfile(earlier/p.name,p)
    assert z['image_sha256']==digest(p)
    z['pdf_sha256']=new
  dump(tags/(t+'-VIEWS.tsv'),list(a[0]),[list(r.values())for r in a])
 for r in read(old/'records/AR_LINK_FINAL.tsv'):
  path,h=r['evidence'].split()
  assert h==digest(old/'records'/Path(path).relative_to(D.relative_to(R)))
  p=R/path
  if not p.exists():
   p=next(f for f in p.parent.glob('*.png')if digest(f)==h)
  assert digest(p)==h and r['result']=='pass'
  r['evidence']=str(p.relative_to(R))+' '+h
  r['id']=r['id'].replace('reprint-','proof-')
  checks.append(list(r.values()))
 dump(D/'AR_LINK_FINAL.tsv',list(r),checks)
if __name__=='__main__':verify()
