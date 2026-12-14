# SPDX-License-Identifier: MIT
"""Construct a read-only canonical image from the partial migration in the submitted ZIP."""
from pathlib import Path
import csv,hashlib,shutil,os
B=Path('trees/ar');D=Path('inputs/ar/layout/ar');O=Path('run/records/ar');F=Path('baseline/ar')
def digest(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def rows(p):
 with p.open(encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter='\t'))
def main():
 m=rows(D/'MOVES.tsv');c=rows(D/'CHANGED.tsv')
 assert len(m)==150 and len(c)==768
 cache,=B.glob('.olp-layout-*')
 output=[];srcs=set()
 for i,r in enumerate(m+c):
  n=r['new_path'];g=B/n;p=cache/f'{i:08d}'
  h=r.get('sha256_after') or r['sha256']
  if g.exists() and i!=469:
   assert digest(g)==h and not p.exists(),n
   continue
  if i==469:p=g
  assert p.exists() and digest(p) in (r['sha256_before'],h),(i,n)
  assert digest(D/'files'/n)==h
  output.append([str(p.relative_to(B)),digest(p),n,h,'prepared payload' if digest(p)!=h else 'same bytes'])
  if p!=g:srcs.add(p)
 assert srcs==set(cache.iterdir())
 assert len(output)==449
 shutil.copytree(B,F,copy_function=os.link,ignore=shutil.ignore_patterns('.olp-layout-*'))
 for _,_,n,h,_ in output:
  p=F/n;p.parent.mkdir(exist_ok=True,parents=True)
  if p.exists():p.unlink()
  shutil.copyfile(D/'files'/n,p);assert digest(p)==h
 with (O/'MIGRATION.tsv').open('w') as f:
  w=csv.writer(f,delimiter='\t');w.writerow('staged input_sha256 destination prepared_sha256 recovery'.split());w.writerows(output)
 print('Restored',len(output),'Canonical image',len(list((F/'content').rglob('*.tex'))))
if __name__=='__main__': main()
