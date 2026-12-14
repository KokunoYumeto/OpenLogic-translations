# SPDX-License-Identifier: MIT
"""Record one working candidate while the release is still in production.
Use a file-specific explanation from its repair register or a list of support
edits. A checkpoint with partial work does not imply release approval.
"""
from events import *
import shutil,difflib
def snapshot(ed,release=False):
 root=Path('work/locale')/ed
 baseline=Path('trees')/ed
 rel=R/'releases'/ed
 assert not (rel/'DRYRUN_SUMMARY.json').exists()
 payload=rel/'repo'
 payload.mkdir(parents=True,exist_ok=True)
 reasons=D/ed/'SUPPORT_CHANGES.tsv'
 notes={x['path']:x['reason']for x in read(reasons)}if reasons.exists()else {}
 changes=collections.defaultdict(list)
 for r in read(R/'REPAIR.tsv'):
  if r.get('edition')==ed:changes[r['file']].append(r)
 names=lambda q:{x.relative_to(q).as_posix():x for x in q.rglob('*') if x.is_file() and '.git' not in x.relative_to(q).parts and '__pycache__'not in x.parts}
 a,b=names(baseline),names(root)
 before={n:sha(p) for n,p in a.items()}
 after={n:sha(p) for n,p in b.items()}
 assert before=={x['path'][5:]:x['sha256'] for x in read(Path('depot')/ed/'FILE_LIST.tsv') if x['path'].startswith('repo/')}
 delta=[];keep=set()
 for n in sorted(a.keys()|b.keys()):
  start,end=before.get(n,''),after.get(n,'')
  if start==end:continue
  what='added'if not start else 'deleted' if not end else 'modified'
  why=notes.get(n,'')
  if changes[n]:why+=' '+' '.join(x['id']+' '+x['reason'] for x in changes[n])
  if not why:
   assert not release,n
   if start and end:
    x,y=(p[n].read_bytes().splitlines(keepends=True)for p in (a,b))
    s=next((k for k,(i,j) in enumerate(zip(x,y),1) if i!=j),min(len(x),len(y))+1)
    why=f"Preserve the working edit of {n} from line {s} ({len(x)} input lines and {len(y)} current lines) for the ongoing comparison. The release decision is open."
   else:why=f"Provisional {ed} {what} path {n} for the active source review. Its disposition remains open."
  if end:
   keep.add(n)
   f=payload/n;f.parent.mkdir(parents=True,exist_ok=True)
   if not f.is_file()or sha(f)!=end:shutil.copyfile(b[n],f)
   assert sha(f)==end
   before[n]=end
  else:del before[n]
  delta.append([n,what,start,end,why.strip()])
 assert before==after
 for n,p in names(payload).items():
  if n not in keep:p.unlink()
 assert set(names(payload))==keep
 write(rel/'REPO_DELTA.tsv','path change sha256_before sha256_after reason',delta)
 write(rel/'FILE_LIST.tsv','path bytes sha256',[[n,b[n].stat().st_size,after[n]]for n in sorted(b)])
 print(ed,len(delta),'changes',len(after),'verified candidate paths')
if __name__=='__main__':snapshot(sys.argv[1],'--release'in sys.argv)
