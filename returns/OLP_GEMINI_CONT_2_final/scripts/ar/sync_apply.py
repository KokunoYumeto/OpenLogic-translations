# SPDX-License-Identifier: MIT
"""Replay a Arabic repair batch in its recorded order. Do not mutate the input tree."""
from pathlib import Path
import json,csv,sys
def apply(root,path):
 assert root.resolve() not in (Path('baseline/ar').resolve(),Path('trees/en').resolve())
 cache={}
 with path.open() as f: rows=list(csv.DictReader(f,delimiter='\t'))
 for r in rows:
  p=root/r['file']
  assert p.resolve().is_relative_to(root.resolve()) and r['edition']=='ar'
  if p not in cache:cache[p]=p.read_text()
  t=cache[p]
  b,a=map(json.loads,(r['before'],r['after']))
  assert b and t.count(b)==1,(r['hunk'],p,t.count(b),b[:30])
  cache[p]=t.replace(b,a)
 for p,t in cache.items():
  if b'\r\n' in p.read_bytes():t=t.replace('\n','\r\n')
  p.write_bytes(t.encode())
 print(path,len(rows),'Arabic edits in',len(cache),'files')
if __name__=='__main__':apply(*map(Path,sys.argv[1:]))
