# SPDX-License-Identifier: MIT
"""Certify the enlarged proofs and printed references across the title-only revision."""
from checks import *
import fitz
here=d/'structure/reinspection/complete'
oldroot=D/'superseded/ar-classical-outline/complete'
before=oldroot/'first_reinspection/complete'
b=l/'builds/complete'
h=obj(b/'OUTLINE.json')
assert h['final_sha256']==sha(b/'open-logic-complete-ar-classical.pdf')
assert h['previous_sha256']==sha(oldroot/'builds/open-logic-complete-ar-classical.pdf')
z=[]
for f in sorted(here.rglob('*.png')):
 n=f.relative_to(here)
 assert sha(f)==sha(before/n)
 z.append([n,sha(f),h['previous_sha256'],h['final_sha256']])
assert len(z)==16
for file,field in [('VIEWS.tsv','pdf_sha256'),('references/REFERENCES.tsv','pdf_sha256')]:
 a,c=read(before/file),read(here/file)
 for x,y in zip(a,c,strict=True):
  assert x.pop(field)==h['previous_sha256'] and y.pop(field)==h['final_sha256'] and x==y
q=d/'structure/reinspection/NAVIGATION_CROPS.tsv'
write(q,'detail sha256 previous_pdf_sha256 revised_pdf_sha256',z)
log('panel-details','proof ends and translation references after the navigation revision','complete '+h['final_sha256'],str(q.relative_to(R))+' '+sha(q),'All fourteen enlarged endings and both enlarged citation lines at 144 dpi retain their exact bytes. Proof numbers, physical page addresses, destination anchors, translation years and link object numbers agree with the earlier copy.',kind=auto)
for t in sys.argv[1:]:
 p=l/'builds'/t
 meta=obj(p/'OUTLINE.json')
 f=p/('open-logic-'+t+'-ar-classical.pdf')
 assert sha(f)==meta['final_sha256']
 with fitz.open(f)as pdf:
  titles=pdf.get_toc(simple=False)
  assert not any(any(v in x for v in ['1EE','latin-','greek-variable','axiomatizable','"060C','  ']) or not x.strip() or x!=x.strip() for k,x,j,a in titles)
  assert len(titles)==(826 if t=='complete'else 734)
  assert all(0<j<=len(pdf)for k,x,j,a in titles)
  changes=read(p/'OUTLINE.tsv')
  for x in changes:
   e=titles[int(x['bookmark'])-1]
   assert e[1]==x['rendered_title']and e[3]['nameddest']==x['destination']and e[2]==int(x['page'])
  log('panel-review-'+t,'navigation title and destination inspection',f.name,str((p/'OUTLINE.tsv').relative_to(R))+' '+sha(p/'OUTLINE.tsv'),f"The {t} reader has {len(titles)} titled destinations and {len(changes)} corrected titles. Every explicit string resolves back to the listed physical page and destination. No hexadecimal set letter, raw alphabet selector or token name remains.",kind=auto)
