# SPDX-License-Identifier: MIT
"""Compare and bind the Persian readers after the one-table layout correction."""
from reader_common import *
from early_views import verify,notes,save_same
import pages,reader_checks
OLD=Path('run/records/superseded/fa-table')
PRIOR=OLD/'releases/fa'
S0=OLD/'records/fa/structure'
S1=R/'structure'
TABLE={'complete':470,'debug':443}
def compare(t,keep=False):
 p,b,d=paths(t)
 assert b.parent==Path('fatables')
 old=PRIOR/'builds'/t
 a=load(old/'GATES.json')
 prior=read(PRIOR/f'PAGE_RECORDS_{t}.tsv')
 assert a['automatic_gate'] and sha(old/p.name)==a['pdf_sha256'] and a['pages']==len(prior)
 root=b/'review'
 current,sheets,h=verify(p,root)
 assert len(current)==len(prior)
 diff=[]
 for i,v in enumerate(prior,1):
  assert v['pdf_sha256']==a['pdf_sha256'] and v['page']==str(i)and v['pdf']==p.name
  assert v['image_sha256']==sha(old/'view'/f'{i:04d}.png')
  assert v['verdict']==('finding'if i==TABLE.get(t)else'pass')
  if v['image_sha256']!=current[i]:diff.append(i)
 print(t,'pages changed',diff)
 if not keep:return diff
 if t in TABLE:assert TABLE[t] in diff
 active=load(d/'GATES.json')
 assert active['source_pdf_sha256']==h and active['pdf_sha256']==sha(d/p.name)
 assert active['automatic_gate'] and active['pages']==a['pages']
 fresh=notes(root.glob('direct*.txt'))
 assert sorted(fresh)==diff
 save_same(root/'SHEETS.tsv',d/'SHEETS.tsv')
 for file in sorted((root/'sheets').glob('*.png')):save_same(file,d/'sheets'/file.name)
 for file in root.glob('direct*.txt'):save_same(file,d/file.name)
 out=[];merged=[]
 for i,(v,w)in enumerate(zip(prior,read(d/'IDENTITY.tsv'),strict=True),1):
  assert v['page']==w['page']==str(i) and w['image_sha256']==current[i]==sha(d/'view'/f'{i:04d}.png')
  assert w['pdf_sha256']==active['pdf_sha256'] and w['native_pdf_sha256']==h
  if i in fresh:
   file,obs,verdict=fresh[i];assert verdict=='pass' and obs!=v['observations']
   basis='reviewed on converged rendering'
  else:
   assert v['image_sha256']==current[i] and v['verdict']=='pass'
   obs=v['observations'];basis='same physical page and identical PNG'
  out.append([i,v['pdf_sha256'],v['image_sha256'],v['verdict'],h,w['pdf_sha256'],current[i],basis])
  merged.append(str(i)+' '+obs+'\n')
 dump(d/'RETAINED_VIEWS.tsv','page prior_pdf_sha256 prior_image_sha256 prior_verdict native_pdf_sha256 pdf_sha256 image_sha256 basis',out)
 (root/'notesMerged.txt').write_text(''.join(merged))
 pages.bind(t)
 for i,(v,w)in enumerate(zip(prior,read(L/f'PAGE_RECORDS_{t}.tsv'),strict=True),1):
  if i not in diff:assert all(v[k]==w[k]for k in v if k!='pdf_sha256')
def transfer(t):
 p,b,d=paths(t)
 assert b.parent==Path('fatables')
 retain=read(d/'RETAINED_VIEWS.tsv')
 passed={int(r['page'])for r in retain if r['prior_image_sha256']==r['image_sha256']and r['prior_verdict']=='pass'}
 detail=[]
 for group in ['qed','proof_order','math_tags']:
  old,new=S0/group/t,S1/group/t
  prefix='closeups/'if group=='qed'else''
  before={v.name:sha(v)for v in (old/prefix).glob('*.png')}
  after={v.name:sha(v)for v in (new/prefix).glob('*.png')}
  assert before==after,(group,'detail views changed')
  detail.extend([[group,file,digest,after[file]]for file,digest in sorted(before.items())])
 q=S1/'qed'/t
 prior=S0/'qed'/t
 ending=[r for r in read(q/'QED.tsv')if r['decision']!='left-clear']
 for a,v in zip(ending,read(prior/'QED_REVIEW.tsv'),strict=True):
  assert a['page']==v['page'] and a['marker']==v['marker'] and v['verdict']=='pass' and int(a['page'])in passed
 save_same(prior/'QED_REVIEW.tsv',q/'QED_REVIEW.tsv')
 review=S0/'proof_order'/(t+'_VISUAL.tsv')
 for v in read(review):
  assert v['verdict']=='pass'and set(map(int,v['physical_pages'].split(',')))<=passed
 for g in ('proof_order','math_tags'):
  for name in (S0/g).glob(t+'-*.tsv'):
   assert sha(name)==sha(S1/g/name.name)
 save_same(review,S1/'proof_order'/review.name)
 dump(d/'RETAINED_DETAILS.tsv','group file prior_image_sha256 image_sha256',detail)
 print(t,len(ending),'magnified endings and',len(read(review)),'order sheets retained')
def gate(t):
 compare(t,True)
 transfer(t)
 reader_checks.gate(t)
if __name__=='__main__':
 assert __debug__ and sys.argv[1]in('compare','gate')
 for t in sys.argv[2:]:globals()[sys.argv[1]](t)
