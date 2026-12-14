# SPDX-License-Identifier: MIT
"""Read an earlier Arabic passage by applying the preceding recorded edits in memory."""
from sync_rows import *
@functools.lru_cache(None)
def before_batch(batch):
 stages=Path(__file__).with_name('batches.txt').read_text().split()
 prior=collections.defaultdict(list)
 for name in stages[:stages.index(batch)]:
  for r in read(OUT.parent/(name+'.tsv')):
   prior[r['file']].append(r)
 return prior
@functools.lru_cache(None)
def passage(batch,f):
 s=readfile(AR/f)
 for r in before_batch(batch)[f]:
  old,new=json.loads(r['before']),json.loads(r['after'])
  if r.get('offset'):k=int(r['offset'])
  else:
   assert s.count(old)==1,(r['hunk'],f)
   k=s.index(old)
  assert s[k:k+len(old)]==old
  s=s[:k]+new+s[k+len(old):]
 return s
