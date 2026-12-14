# SPDX-License-Identifier: MIT
"""Preserve timing for superseded running jobs without assigning them any release verdict."""
from build_reprint import *
def check_prior():
 frozen={v['path']:v for v in read(ARCHIVE/'FILES.tsv')}
 assert len(frozen)==158
 for rel,r in frozen.items():
  path=ARCHIVE/rel
  assert path.stat().st_size==int(r['bytes'])and sha(path)==r['sha256']
 prior=ARCHIVE/'records/fa/toolchain'
 older=manifest(prior/'build-input.tsv')
 current=manifest(RECS/'build-input.tsv')
 assert set(older)==set(current)
 diff=[n for n,h in older.items()if h!=current[n]]
 assert diff==[LAYOUT]
 actual={x['file']:x for x in read(R/'axiom_trials/CHANGES.tsv')}[LAYOUT]
 assert actual['before_sha256']==older[LAYOUT]and actual['after_sha256']==current[LAYOUT]
 records=read(prior/'BUILD_PASSES.tsv')
 later=[]
 for t in BOOKS:
  p,b,d=paths(t,BASE)
  assert sha(b/'build-input.tsv')==sha(prior/'build-input.tsv')
  reports=re.findall(r'^(\S+Z) '+t+r' (\d+) (\d+) pages$',(BASE/(t+'.log')).read_text(),re.M)
  for i,(dt,num,count)in enumerate(reports,1):
   assert int(num)==i
   q=b/'passes'/num/p.name
   with fitz.open(q)as doc:assert len(doc)==int(count)and not doc.is_repaired
   row=[dt,t,num,count,str(q.stat().st_size),sha(q),sha(q.with_suffix('.log')),sha(q.with_suffix('.fls')),sha(q.with_suffix('.aux'))]
   if i==1:
    assert row==next(list(v.values())for v in records if v['target']==t)
   else:later.append(row)
 dump(RECS/'SUPERSEDED_CONTINUATION.tsv',' '.join(records[0].keys()),later)
 print(len(frozen),'archived files verified and',len(later),'later passes of the superseded revision')
def compare():
 rows=[]
 for t in ('sets','basics'):
  old=ARCHIVE/'releases/fa'
  new=L
  p=old/'builds'/t
  d=new/'builds'/t
  oldpages=read(old/f'PAGE_RECORDS_{t}.tsv')
  newpages=read(new/f'PAGE_RECORDS_{t}.tsv')
  pairs=zip(read(p/'IDENTITY.tsv'),read(d/'IDENTITY.tsv'),oldpages,newpages,strict=True)
  sig=sha(BASE/t/'review/notes001.txt')
  assert sig==sha(ARCHIVE/'review'/t/'notes001.txt')
  for n,(x,y,v,w) in enumerate(pairs,1):
   assert x['page']==y['page']==v['page']==w['page']==str(n)
   assert x['image_sha256']==y['image_sha256']==v['image_sha256']==w['image_sha256']
   assert x['rgb108_sha256']==y['rgb108_sha256'] and x['sheet_sha256']==y['sheet_sha256']
   assert v['pdf_sha256']==x['pdf_sha256'] and w['pdf_sha256']==y['pdf_sha256']
   assert v['verdict']==w['verdict']=='pass'
   rows.append([t,n,v['pdf_sha256'],w['pdf_sha256'],x['image_sha256'],x['rgb108_sha256'],x['sheet_sha256'],sig,int(v['observations']==w['observations'])])
 assert len(rows)==8
 dump(RECS/'STANDALONE_COMPARISON.tsv','target page initial_pdf_sha256 reprint_pdf_sha256 shared_image_sha256 shared_rgb108_sha256 shared_sheet_sha256 initial_notes_sha256 same_observation',rows)
 print(len(rows),'standalone images identical at both resolutions')
if __name__=='__main__':
 check_prior()
 compare()
