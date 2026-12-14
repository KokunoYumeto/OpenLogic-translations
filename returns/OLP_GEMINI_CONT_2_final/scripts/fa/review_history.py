# SPDX-License-Identifier: MIT
"""Check the archived Persian book inspections, starting from their actual notes and images."""
from reader_common import *
from early_views import notes
from reprint import PRIOR,S0,OLD,TABLE
WARM=Path('run/records/superseded/fa-warm')
def inspected(t):
 d=PRIOR/'builds'/t
 g=load(d/'GATES.json')
 h=sha(d/g['pdf'])
 assert h==g['pdf_sha256']
 earlier={}
 for k in range(1,3 if t=='complete' else 2):
  root=WARM/(t+'-'+str(k))
  raw=notes(root.glob('notes*.txt'))
  source=read(root/'SOURCE.tsv')
  sheets=read(root/'SHEETS.tsv')
  digest=sha(root/g['pdf'])
  assert len(raw)==len(read(root/'PAGE_RECORDS.tsv'))
  for w in read(root/'PAGE_RECORDS.tsv'):
   i=int(w['page'])
   file,obs,v=raw[i]
   assert w['pdf_sha256']==digest==source[i-1]['native_pdf_sha256']
   assert w['page']==source[i-1]['page'] and w['image_sha256']==source[i-1]['image_sha256']
   assert w['observations']==obs and w['verdict']==v
   assert i not in earlier
   pic=f'{i:04d}.png'
   view=root/'view'/pic
   assert sha(view if view.exists() else d/'view'/pic)==w['image_sha256']
   a=sheets[(i-1)//12]
   assert int(a['start'])<=i<=int(a['end'])
   f=root/'sheets'/a['file']
   assert sha(f if f.exists()else d/'sheets'/f.name)==a['sha256']
   earlier[i]=(str(k),digest,w['image_sha256'],a['sha256'],file,obs,v)
 direct=notes(d.glob('direct*.txt'))
 records=PRIOR/f'PAGE_RECORDS_{t}.tsv'
 assert len(earlier)==g['pages']==len(read(records))
 seen=[]
 for i,(x,y,z)in enumerate(zip(read(records),read(d/'RETAINED_VIEWS.tsv'),read(d/'IDENTITY.tsv'),strict=True),1):
  assert x['page']==y['page']==z['page']==str(i)
  assert x['pdf_sha256']==y['pdf_sha256']==z['pdf_sha256']==h
  assert x['image_sha256']==y['image_sha256']==z['image_sha256']==sha(d/'view'/f'{i:04d}.png')
  k,pdf,im,sheet,file,obs,v=earlier[i]
  assert (k,pdf,im,sheet,file)==tuple(y['prior_'+f] for f in ('pass','pdf_sha256','image_sha256','sheet_sha256','notes'))
  if im!=x['image_sha256']:
   file,obs,v=direct[i]
   assert y['basis']=='reviewed on converged rendering'
   seen.append(i)
  else:assert y['basis']=='same physical page and identical PNG'
  assert file==y['observation_source'] and obs==x['observations']
  assert v==x['verdict']==('finding'if i==TABLE[t]else'pass')
 assert seen==sorted(direct)
 q=S0/'qed'/t
 qidx=[z for z in read(q/'QED.tsv')if z['decision']!='left-clear']
 for z,r in zip(qidx,read(q/'QED_REVIEW.tsv'),strict=True):
  assert z['sha256']==h and r['page']==z['page'] and r['marker']==z['marker']
  assert r['observations'] and r['verdict']=='pass'
  assert (q/'closeups'/f"page-{int(r['page']):04d}-mark-{int(r['marker']):02d}.png").is_file()
 order=S0/'proof_order'
 report=load(order/(t+'.json'))
 assert report['sha256']==h and all(sha(S0/f)==a for f,a in report['files'].items())
 reviews=read(order/(t+'_VISUAL.tsv'))
 details=0
 checked=0
 for cat in ('VIEWS','IMPLICATIONS','ITEMS','PREMISES','CONVERSIONS'):
  base=S0/'math_tags' if cat=='VIEWS'else order
  clips=read(base/(t+'-'+cat+'.tsv'))
  assert all(sha(base/t/c['image'])==c['image_sha256']for c in clips)
  details+=len(clips)
  j=0
  for a,b in zip(read(base/(t+'-'+cat+'-sheets.tsv')),[v for v in reviews if v['group']==cat],strict=True):
   assert a['sha256']==b['image_sha256']==sha(base/t/a['file'])
   assert b['verdict']=='pass' and b['observations'] and b['sheet']==a['file']
   assert int(b['first'])==int(a['first'])==j+1 and b['last']==a['last']
   assert b['physical_pages'].split(',')==[x['physical_page']for x in clips[j:int(a['last'])]]
   j=int(a['last'])
   checked+=1
  assert j==len(clips)
 assert checked==len(reviews)
 bar=OLD/'observed'/t
 bars=read(bar/'INSPECTED.tsv')
 for a,b in zip(read(S0/'bars'/t/'DETAILS.tsv'),bars,strict=True):
  assert b['observation'] and b['page']==a['page'] and b['pdf_sha256']==h
  assert b['image_sha256']==a['image_sha256']==sha(bar/a['file'])==sha(S0/'bars'/t/a['file'])
  assert b['verdict']==('finding' if int(a['page'])==TABLE[t] else 'pass')
 just=S0/'justifications'
 views={x['crop']:x['crop_sha256'] for x in read(just/'VIEWS.tsv') if x['verdict']=='clear' and x['observation']}
 branch=[a for a in read(just/'WARNINGS.tsv')if a['target']==t]
 assert len(branch)==5
 for a in branch:assert a['pdf_sha256']==h and a['crop_sha256']==views[a['crop']]==sha(just/a['crop'])
 return [t,h,len(earlier),len(seen),len(read(records)),TABLE[t],len(qidx),details,checked,len(bars),len(branch),sha(records),sha(d/'RETAINED_VIEWS.tsv')]
if __name__=='__main__':
 assert __debug__
 refs=read(OLD/'BUILD_FILES.tsv')
 for x in refs:assert sha(OLD/x['path'])==x['sha256'] and (OLD/x['path']).stat().st_size==int(x['bytes'])
 rows=[inspected(t) for t in BOOKS]
 out=R/'structure/ARCHIVED_REVIEWS.tsv'
 dump(out,'target pdf_sha256 first_views changed_views_checked_again linked_views finding_page magnified_endings proof_crops proof_sheets grids branch_warnings page_records_sha256 retained_views_sha256',rows)
 print(len(refs),'archived file digests checked',sha(out))
