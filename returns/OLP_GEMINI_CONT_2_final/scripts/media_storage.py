# SPDX-License-Identifier: MIT
"""Verify a second working copy of retired images against its first delivered ZIP."""
from save_c2 import *
out=R/'records/MEDIA_STORAGE.tsv'
index=rows(R/'FILE_LIST.tsv')
prev={r['sha256']:r['first_saved']for r in rows(R/'records/EXHIBITS.tsv')}
def eligible(n):
 return n.startswith('records/superseded/') and superseded(n,Path(n))
targets=[r for r in index if eligible(r['path']) and (R/r['path']).is_file()]
assert targets
needed=collections.defaultdict(set)
for r in targets:
 n=r['path'];h=r['sha256']
 assert sha(R/n)==h
 if h in prev:needed[prev[h]].add(h)
 else:print('kept',n)
backups={}
for label,hs in sorted(needed.items()):
 vols=list((Path('deliveries')/label).glob('*.zip'))
 assert vols
 def existing(z):
  for v in vols:
   with zipfile.ZipFile(v)as f:
    if z in f.namelist():
     with f.open(z)as g:
      import io
      return list(csv.DictReader(io.TextIOWrapper(g),delimiter='\t'))
  raise ValueError(z)
 earlier=existing('FILE_LIST.tsv')
 byhash={r['sha256']:r for r in earlier if r['source']=='volume'}
 queues=collections.defaultdict(list)
 for h in hs:
  if h in byhash:
   r=byhash[h];queues[r['volume']].append(r)
 for number,data in queues.items():
  archive=next(v for v in vols if v.name==label+'_part'+number+'.zip' or v.name==label+'.zip')
  with zipfile.ZipFile(archive)as z:
   for r in data:
    with z.open(r['path'])as f:
     assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']
    backups[r['sha256']]=[archive.name,r['path']]
 result=sum(h in backups for h in hs)
 print(label,len(hs),result)
memo=[list(r.values())for r in rows(out)] if out.exists()else []
todo=[]
for r in targets:
 n=r['path'];h=r['sha256']
 if h not in backups:continue
 memo.append([n,r['bytes'],h,prev[h],*backups[h]])
 todo.append((R/n,h))
print('Proved',len(todo),'of',len(targets),'bytes',sum(p.stat().st_size for p,h in todo))
if '--retain-archive-only'in sys.argv:
 write(out,'path bytes sha256 first_saved archive archive_member',memo)
 for p,h in todo:
  assert sha(p)==h
  p.unlink()
