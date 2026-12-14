# SPDX-License-Identifier: MIT
"""Audit restored offline stages entirely from release files. No repository required."""
import csv,json,sys,zipfile,hashlib
from pathlib import Path
from restore_c2 import sha,rows,path
def check(root,ed):
 release=path(root,'releases/'+ed)
 stage=json.loads((release/'DRYRUN_SUMMARY.json').read_text())
 assert stage['final'] and stage['publication']['status']=='NOT RUN'
 files={x['path']:(int(x['bytes']),x['sha256']) for x in rows(release/'FILE_LIST.tsv')}
 delta=rows(release/'REPO_DELTA.tsv')
 assert len(delta)==len(set(x['path'] for x in delta))
 payload={q.relative_to(release/'repo').as_posix() for q in (release/'repo').rglob('*')if q.is_file()}
 assert payload==set(x['path'] for x in delta if x['sha256_after'])
 for r in delta:
  f=r['path']
  if not r['sha256_after']:assert f not in files
  else:assert r['sha256_after']==files[f][1]==sha(path(release/'repo',f))
 assets=release/'assets'
 for r in stage['assets']:
  g=path(assets,r['name']);assert g.stat().st_size==r['bytes']and sha(g)==r['sha256']
  if g.suffix=='.zip':
   with zipfile.ZipFile(g)as z:
    a=[i for i in z.infolist() if not i.is_dir()]
    assert len(a)==len(files)
    prefix=''if a[0].filename in files else a[0].filename.split('/')[0]+'/'
    seen=set()
    for i in a:
     assert i.filename.startswith(prefix)
     f=i.filename[len(prefix):]
     assert f not in seen
     seen.add(f)
     with z.open(i)as s:assert (i.file_size,hashlib.file_digest(s,'sha256').hexdigest())==files[f],f
    assert seen==files.keys()
 n=0
 for t,g in {**stage['readers'],**stage.get('standalone',{})}.items():
  reviews=rows(release/f'PAGE_RECORDS_{t}.tsv')
  assert g['pages']==g['pages_reviewed']==len(reviews)
  assert all(x['verdict']=='pass' and int(x['page'])==j and g['pdf_sha256']==x['pdf_sha256'] and x['observations'].strip() for j,x in enumerate(reviews,1))
  # The record, the nominated PDF and the actual retained image must all agree.
  b=release/'builds'/t
  assert len({v['observations']for v in reviews})==len(reviews)
  assert len({v['pdf']for v in reviews})==1
  assert sha(path(b,reviews[0]['pdf']))==g['pdf_sha256']
  assert len(list((b/'view').glob('*.png')))==len(reviews)
  assert all(sha(b/'view'/f'{j:04d}.png')==v['image_sha256'] for j,v in enumerate(reviews,1))
  if t.startswith('complete'):
   assert sum(a['sha256']==g['pdf_sha256'] for a in stage['assets'])==1
  else:
   assert not any(a['sha256']==g['pdf_sha256'] for a in stage['assets'])
  n+=len(reviews)
 print(ed,len(files),'archive files',len(delta),'delta entries',n,'pages',stage['tag'],flush=True)
if __name__=='__main__':
 for ed in sys.argv[2:]:check(Path(sys.argv[1]),ed)
