# SPDX-License-Identifier: MIT
"""After extracting the checkpoint volumes together, fill identical files by digest.
Run from the workspace root. cp is the joint verified CP09 extraction and run is
the extraction of the latest checkpoint alone. Split assets reassemble here.
"""
from pathlib import Path
import csv,hashlib,shutil,sys,os
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def path(base,n):
 assert n and not Path(n).is_absolute() and '..' not in Path(n).parts
 p=base/n;assert p.resolve().is_relative_to(base.resolve())
 return p
def restore(root,prior):
 table=rows(root/'FILE_LIST.tsv')
 assert len(table)==len(set(r['path']for r in table))
 skipped=[];count=0
 for r in sorted(table,key=lambda r:r['source']=='same bytes'):
  p=path(root,r['path'])
  if r['source'] in ('omitted','earlier checkpoint'):
   skipped.append(r['path']);continue
  if not p.exists():
   p.parent.mkdir(parents=True,exist_ok=True)
   tmp=p.with_name(p.name+'.building')
   with tmp.open('wb') as f:
    if r['source']=='pieces':
     for piece in rows(root/'SPLIT_FILES.tsv'):
      if piece['file']!=r['path']:continue
      q=path(root,piece['piece']);assert sha(q)==piece['sha256']
      with q.open('rb') as src:shutil.copyfileobj(src,f,1048576)
    else:
     assert r['source'] in ('CP09','same bytes'),p
     q=path(prior if r['source']=='CP09' else root,r['stored_as'])
     with q.open('rb') as src:shutil.copyfileobj(src,f,1048576)
   assert sha(tmp)==r['sha256'];tmp.replace(p)
  assert p.is_file() and p.stat().st_size==int(r['bytes']) and sha(p)==r['sha256'],p
  count+=1
 print('Verified',count,'files. Regenerable or previously stored items:',len(skipped))
if __name__=='__main__':restore(*(map(Path,sys.argv[1:] or ['run','cp'])))
