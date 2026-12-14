# SPDX-License-Identifier: MIT
"""Consolidate the second review with its prior print and unchanged standalone jobs."""
from events import *
import shutil,subprocess,collections
from c2_ledger import pages
a=D/'superseded/ps-first';p=D/'ps';l=R/'releases/ps'
def bind():
 old=a/'records'
 q=Path('structure/qed/complete')
 v=read(old/q/'QED_REVIEW.tsv')
 for r in v:
  n='closeups/page-'+r['page'].zfill(4)+'-mark-'+r['marker'].zfill(2)+'.png'
  assert sha(old/q/n)==sha(p/q/n)
 assert sha(old/q/'QED_BINDINGS.tsv')==sha(p/q/'QED_BINDINGS.tsv')
 shutil.copyfile(old/q/'QED_REVIEW.tsv',p/q/'QED_REVIEW.tsv')
 rec=read(old/'PROOFTREES_complete.tsv');text=''
 for r in rec:
  n=int(r['physical_page'])
  if n!=599:
   assert r['image_sha256']==sha(l/'builds/complete/view'/f'{n:04d}.png')
   note=r['observations']
  else:note='The proof below table 54.2 has separate row numbers and merged justifications. The adjusted modal premises above it now clear both borders. '+r['observations']
  text+=str(n)+' '+note+'\n'
 subprocess.run([sys.executable,'-B','run/scripts/ps/prooftrees.py','complete'],input=text,text=True,check=True)
 print(len(v),'identical QED closeups and',len(rec),'proof-tree annotations')
def firstchecks(t):
 old=a/f'PAGE_RECORDS_{t}.tsv'
 h=read(old)
 for r in h:
  if r['verdict']=='finding':
   add(f"draft-contact-{t}-{r['page']}",'ps','modal rule before clearance adjustment',t+' '+r['page'],str(old.relative_to(R))+' '+r['image_sha256'],r['observations'],'finding',review)
 assert sum(x['verdict']=='finding' for x in h)==3
def book(t):
 b=l/'builds'/t
 g=obj(b/'GATES.json')
 a1=read(p/t/'DRAFT_IDENTITY.tsv')
 v=read(l/f'PAGE_RECORDS_{t}.tsv')
 assert len(v)==len(a1)==g['pages'] and sha(b/g['pdf'])==g['pdf_sha256'] and g['automatic_gate']
 for i,(r,j) in enumerate(zip(v,a1),1):
  assert int(r['page'])==i and r['pdf_sha256']==g['pdf_sha256'] and r['image_sha256']==j['image_sha256'] and r['verdict']=='pass'
  add(f'final-{t}-{i}','ps','verified current page',t+' '+str(i),f"releases/ps/PAGE_RECORDS_{t}.tsv, "+j['review']+', '+r['image_sha256'],r['observations'],kind=(review if j['review']=='inspect revised linked page' else carry))
 path='releases/ps/builds/'+t+'/'
 def log(n,check,why):
  add('final-'+t+'-'+n,'ps',check,t,path+n+' '+sha(b/n),why)
 log('GATES.json','final clean print',f"All {len(v)} {t} pages have ink and no missing glyphs or raw markers. No TeX errors, missing characters, undefined references or citations, or duplicate labels. Maximum box excess {g['max_pt']} pt.")
 z=obj(b/'LINK_EVIDENCE.json')
 assert z['unresolved']==0 and z['equal_rgb_and_text'] and z['link_actions_preserved']
 log('LINK_EVIDENCE.json','final links',f"The {t} conversion kept text, pixels and actions on {g['pages']} pages. {z['original_links']} original rectangles and {z['extra_links']} additional regions. No unresolved graphic.")
 for i,r in enumerate(read(b/'ITEM_ARROWS.tsv'),1):
  assert r['verdict']=='pass' and r['pdf_sha256']==g['pdf_sha256']
  add(f'final-implication-{t}-{i}','ps','linked implication order',t+' page '+r['page'],path+'ITEM_ARROWS.tsv, row '+str(i),f"{r['expected_left']} precedes the arrow at {r['arrow_x_pt']} pt. {r['expected_right']} follows it on baseline {r['baseline_pt']} pt. Native links point to the corresponding statements.")
 for j,r in enumerate(read(p/f'PROOFTREES_{t}.tsv'),1):
  assert r['verdict']=='pass' and r['pdf_sha256']==g['pdf_sha256']
  add(f'final-tree-{t}-{j}','ps','merged tableau label',t+' '+r['physical_page'],f"records/ps/PROOFTREES_{t}.tsv, warning at "+r['log_line'],r['observations'],kind=review)
 q=p/f'structure/qed/{t}'
 v=read(q/'QED_REVIEW.tsv')
 marks=read(q/'QED.tsv')
 assert len(marks)==len(read(q/'QED_BINDINGS.tsv'))
 add('final-squares-'+t,'ps','side and ink clearance',t,'records/ps/structure/qed/'+t+'/QED.tsv '+sha(q/'QED.tsv'),f"{len(marks)} squares match the {t} proof endings. {len(v)} magnifications resolve the neighboring ink tests.")
 for r in v:
  assert r['verdict']=='pass'
  add(f"final-qed-{t}-{r['page']}-{r['marker']}",'ps','proof ending detail',t+' page '+r['page']+' mark '+r['marker'],'records/ps/structure/qed/'+t+'/QED_REVIEW.tsv',r['observations'],kind=review)
 z=obj(b/'MARGINS.json')
 log('MARGINS.json','diagnostic margins',f"All {z['spans']} {t} label spans over {z['pages']} pages were accounted for. There were {z['flags']} reported overlaps.")
 z=obj(b/'FRAMES.json')
 log('FRAMES.json','full-width frame test',f"{z['frames']} segments checked against the {t} reader. The empty-segment count is {len(z['empty_segments'])}.")
 x=read(p/'arrow_input'/f'TABLES_{t}_updated.tsv')
 assert all(r['result']=='pass' for r in x)
 add('final-split-'+t,'ps','split sequent order',t,f'records/ps/arrow_input/TABLES_{t}_updated.tsv',f"All {len(x)} lines passed the left and right edge tests for {t}. Empty right sides account for {sum(r['expected_first_code']=='empty'for r in x)} of these.")
if __name__=='__main__':
 for a0 in sys.argv[1:]:
  op,*args=a0.split('/');globals()[op](*args)
