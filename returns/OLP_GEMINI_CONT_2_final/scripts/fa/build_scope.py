# SPDX-License-Identifier: MIT
"""Compare native content streams when both layouts consume equivalent auxiliary state."""
from build_reprint import *
def scope(job,old,num,table=False):
 base,new=(NEW,Path('fatables')) if table else (BASE,NEW)
 a=base/job/'passes'/str(old)
 b=new/job/'passes'/str(num)
 name=paths(job,base)[0].name
 q,r=[d/name for d in (a,b)]
 prior=[]
 for e in ['aux','out','toc','thm','bbl','pcr','prb']:
  l,m=q.with_suffix('.'+e),r.with_suffix('.'+e)
  assert l.is_file()==m.is_file()
  if l.is_file():
   prior.append([e,l.stat().st_size,m.stat().st_size,sha(l),sha(m),int(l.read_bytes()==m.read_bytes())])
 pages=[]
 with fitz.open(q)as l,fitz.open(r)as m:
  assert len(l)==len(m)
  for n,(x,y)in enumerate(zip(l,m,strict=True),1):
   oldhash,newhash=[hashlib.sha256(z.read_contents()).hexdigest()for z in (x,y)]
   pages.append([n,oldhash,newhash,int(oldhash==newhash)])
 affected=[row[0]for row in pages if not row[-1]]
 print(job,old,num,'changed pages',len(affected),affected[:20], 'matching auxiliaries',sum(z[-1]for z in prior),len(prior))
 dest=RECS/f'LAYOUT_{job}_{old}_{num}'
 dump(dest.with_suffix('.tsv'),'page prior_stream_sha256 reprint_stream_sha256 equal',pages)
 dump(dest.with_name(dest.name+'_FILES.tsv'),'suffix prior_bytes reprint_bytes prior_sha256 reprint_sha256 equal',prior)
 save(dest.with_suffix('.json'),dict(target=job,prior_pass=old,prior_sha256=sha(q),reprint_pass=num,
     reprint_sha256=sha(r),pages=len(pages),changed_streams=affected,auxiliary_files=len(prior),
     matching_auxiliary_files=sum(z[-1]for z in prior),page_report_sha256=sha(dest.with_suffix('.tsv')),
     file_report_sha256=sha(dest.with_name(dest.name+'_FILES.tsv'))))
 if table:
  assert affected=={'complete':[470],'debug':[443]}.get(job,[])
  assert all(z[-1]for z in prior)
  return len(pages),len(prior),affected
def table_scope(jobs):
 from build_tables import ARCHIVE,PRE,NEW,LAYOUT
 old=ARCHIVE/'releases/fa/builds'
 src=ARCHIVE/'records/fa/toolchain'
 target=Path('fatables')
 assert PRE==Path('fafinal') and NEW==target
 a,b=[manifest(f/'build-input.tsv')for f in (src,RECS)]
 assert set(a)==set(b) and [k for k in a if a[k]!=b[k]]==[LAYOUT]
 row,=read(R/'table_trials/CHANGES.tsv')
 assert row['file']==LAYOUT and row['old_sha256']==sha(ARCHIVE/'prior-layout.sty')==a[LAYOUT]
 assert row['new_sha256']==sha(WORK/LAYOUT)==b[LAYOUT]
 rows=[]
 for t in jobs:
  p,folder,d=paths(t,NEW)
  anchor=load(old/t/'NATIVE.json')
  previous=anchor['passes']
  assert sha(PRE/t/'passes'/str(previous)/p.name)==anchor['sha256']
  assert sha(folder/'build-input.tsv')==sha(RECS/'build-input.tsv')
  if '--draft'in sys.argv:
   snapshots=[1]
  else:
   control=load(d/'NATIVE.json')
   assert sha(p)==control['sha256'] and sha(p.with_suffix('.log'))==control['engine_log']
   snapshots=range(1,control['passes']+1) if t in BOOKS else [control['passes']]
  for n in snapshots:
   f=folder/'passes'/str(n)/p.name
   k=f.with_suffix('.log').read_text().count('OLP-FA-TRUTH-HEADING=source-order')
   assert k==int(t in BOOKS)
   count,aux,affected=scope(t,previous,n,True)
   rows.append([t,previous,anchor['sha256'],n,sha(f),count,k,aux,len(affected),','.join(map(str,affected)),sha(RECS/f'LAYOUT_{t}_{previous}_{n}.json')])
 if tuple(jobs)==TARGETS and '--draft'not in sys.argv:
  dump(RECS/'TABLE_REPRINT.tsv','target prior_pass prior_native_sha256 pass native_sha256 pages table_hook_hits equal_auxiliaries changed_streams pages_changed report_sha256',rows)
if __name__=='__main__':
 if '--table'in sys.argv:table_scope([q for q in sys.argv[1:]if q in TARGETS]or TARGETS)
 else:scope(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
