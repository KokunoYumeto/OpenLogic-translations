# SPDX-License-Identifier: MIT
"""Reattach navigable-reader evidence only when each earlier visual object still matches."""
from reader_common import *
from outline_archive import ROOT
import pages,reader_checks,arrow_neighbors
t='complete'
old=ROOT/t
f=R/'structure/navigation'
b=L/'builds'/t
def verify_images():
 images=[]
 for x in read(old/'ORIGINALS.tsv'):
  first=Path('run')/x['preserved_path']
  assert sha(first)==x['sha256']
  if first.suffix!='.png':continue
  second=Path('run')/x['previous_path']
  assert sha(second)==x['sha256'],second
  images.append(list(x.values()))
 for left,right in zip(read(old/'builds/IDENTITY.tsv'),read(b/'IDENTITY.tsv'),strict=True):
  assert all(left[k]==right[k]for k in left if k!='pdf_sha256')
 dump(f/'IMAGES.tsv','current_path earlier_path sha256',images)
 return len(images)
def review():
 # Regenerated order, bar, neighbor and QED sheets have to be byte identical.
 prior=load(old/'builds/READER_CHECKS.json')
 new=load(b/'GATES.json');g=load(b/'OUTLINE.json')
 assert new['pdf_sha256']==g['final_sha256'] and prior['pdf_sha256']==g['previous_sha256']
 assert prior['source_pdf_sha256']==new['source_pdf_sha256']
 count=verify_images()
 # Recheck the earlier pass judgments in the two visual tables that identify the old PDF.
 for sub in ('figures/complete','structure/relations/complete'):
  initial=old/'records'/sub/'VISUAL.tsv'
  notes=read(initial)
  for row in notes:
   assert row['pdf_sha256']==prior['pdf_sha256'] and row['verdict']=='pass'
   row['pdf_sha256']=new['pdf_sha256']
  dump(R/sub/'VISUAL.tsv',' '.join(notes[0].keys()),[list(r.values())for r in notes])
 for sub in ('structure/bars/complete/VISUAL.tsv','structure/proof_order/complete_VISUAL.tsv','structure/qed/complete/QED_REVIEW.tsv','structure/arrow_neighbors/complete/VISUAL.tsv'):
  assert sha(old/'records'/sub)==sha(R/sub)
 arrow_neighbors.verify(t)
 pages.bind(t)
 before=read(old/'PAGE_RECORDS_complete.tsv')
 now=read(L/'PAGE_RECORDS_complete.tsv')
 for left,right in zip(before,now,strict=True):
  assert left['pdf_sha256']==prior['pdf_sha256'] and right['pdf_sha256']==new['pdf_sha256']
  assert all(left[k]==right[k]for k in left if k!='pdf_sha256')
 reader_checks.gate(t)
 print('verified',count,'images, all page judgments and all additional views')
def ledger():
 import checks,detail_ledger as dl
 label='c2-ar-classical-'
 links=[]
 def emit(i,test,target,evidence,why,state='pass',kind=checks.review):
  a=label+i;b=label+'navigation-'+i
  assert a in checks.old and checks.old[a][4]==state=='pass',a
  if i.startswith('arrows-'):
   why=why.replace('have a following mathematical glyph','have a following non-Scheherazade mathematical glyph').replace('prose or baseline changes','Scheherazade or baseline changes')
  if i=='neighbors-complete':why=why.replace('Clarification of c2-ar-classical-arrows-complete. ','')
  links.append([a,b,'title-only revision',test])
  record('navigation-'+i,test,target,evidence,why,state,kind)
 record=checks.log
 dl.log=emit
 checks.log=emit
 dl.scans(t);dl.proofs(t);arrow_neighbors.register(t)
 checks.log=record
 for i in ['view-'+str(j)for j in range(1,764)]+['gates']:
  before=label+'resolved-complete-'+i;after=label+'navigation-complete-'+i
  assert before in checks.old
  links.append([before,after,'title-only revision',checks.old[before][2]])
 assert len(set(r[1]for r in links))==len(links)
 dump(f/'CHECK_LINKS.tsv','previous_id current_id revision check',links)
 prior=load(old/'builds/READER_CHECKS.json');now=load(b/'READER_CHECKS.json')
 n=len(read(f/'IMAGES.tsv'))
 record('navigation-transfer-complete','printed and enlarged evidence retention',now['pdf'],'records/ar-classical/structure/navigation/IMAGES.tsv and CHECK_LINKS.tsv '+sha(f/'CHECK_LINKS.tsv')+', records/superseded/ar-classical-outline/complete/ORIGINALS.tsv',f"All {n} images have matching SHA-256 values, including 763 physical pages and their full sheets. Each printed page also has the same 108 dpi RGB sample hash after the title revision. The previous PDF is {prior['pdf_sha256']} and the current one is {now['pdf_sha256']}.",kind=checks.auto)
 print(len(links),'mapped IDs,',n,'images')
def check():
 import checks
 links=read(f/'CHECK_LINKS.tsv')
 assert all(checks.old[x['previous_id']][4]==checks.old[x['current_id']][4]=='pass'for x in links)
 assert all(checks.old[x['previous_id']][2]==checks.old[x['current_id']][2]==x['check']for x in links)
 print(len(links),'paired final statements')
if __name__=='__main__':
 for act in sys.argv[1:]:{'review':review,'ledger':ledger,'check':check}[act]()
