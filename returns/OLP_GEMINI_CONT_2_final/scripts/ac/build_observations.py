# SPDX-License-Identifier: MIT
"""Carry a detailed visual reading only for the same crop bytes at the same physical position."""
from reader_common import *
WARN=R/'structure/justifications'
AREAS=[
 (Path('ac_temp/justifications')/'WARNINGS.tsv','page',10,WARN/'VIEWS.tsv'),
 (R/'toolchain/rims/FINAL.tsv','physical',9,R/'toolchain/rims/OBSERVATIONS.tsv'),
 (WARN/'joint/LOCATIONS.tsv','page',4,WARN/'joint/OBSERVATIONS.tsv')]
TABLE=R/'toolchain/CLOSE_READINGS.tsv'
def capture():
 rows=[]
 for t in BOOKS:
  d=Path('ac_temp/clearance')/t
  comments=dict(line.split(maxsplit=1)for line in (d/'READ.txt').read_text().splitlines()if line.strip())
  for row in read(d/'IMAGES.tsv'):
   key=row['crop']
   assert row['crop_sha256']==sha(d/key)
   rows.append([t,row['page'],key,row['crop_sha256'],comments.pop(key)])
  assert not comments
 assert len(rows)==23
 dump(TABLE,'target page crop crop_sha256 observation',rows)
def bind():
 seen={r['crop']:r for r in read(TABLE)}
 assert len(seen)==23
 tables=[]
 for path,field,n,destination in AREAS:
  saved=[]
  for r in read(path):
   key=r['crop']
   a=seen.pop(key)
   assert a['target']==r['target'] and a['page']==r[field],r
   assert a['crop_sha256']==sha(path.parent/key)==r['crop_sha256'],r
   assert len(a['observation'])>=30
   saved.append([key,a['crop_sha256'],'clear',a['observation']])
  assert len(saved)==n
  tables.append((destination,saved))
 assert not seen
 for destination,saved in tables:
  dump(destination,'crop crop_sha256 verdict observation',saved)
  print(destination,len(saved),'linked and reviewed crop hashes matched')
if __name__=='__main__':
 assert __debug__
 if '--capture' in sys.argv:capture()
 else:bind()
