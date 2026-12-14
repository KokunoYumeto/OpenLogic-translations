# SPDX-License-Identifier: MIT
"""Recover non-chapter preimages from the submitted Arabic snapshot and old layout map, admitting only exact hashes."""
from pathlib import Path
import csv,hashlib,zipfile,collections,re,itertools
def h(b):return hashlib.sha256(b).hexdigest()
def read(p):
 with open(p,encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f,delimiter='\t'))
def support():
 tree=Path('trees/ar');layout=Path('inputs/ar/layout/ar')
 need={r['sha256_before']:r['new_path']for r in read(layout/'CHANGED.tsv')if r['old_path']!='new'and not r['new_path'].startswith('content/')}
 data={};origins={}
 def check(b,where):
  key=h(b)
  if key in need:
   data.setdefault(need[key],b);origins.setdefault(need[key],where)
 for r in read('depot/ar/FILE_LIST.tsv'):
  if r['sha256'] in need:
   p=r['path'].removeprefix('repo/');check((tree/p).read_bytes(),p)
 labels={Path(x).name for x in need.values()}
 for f in sorted(tree.rglob('*.zip')):
  with zipfile.ZipFile(f)as z:
   for r in z.infolist():
    if Path(r.filename).name in labels and r.file_size<2*1024*1024:
     b=z.read(r)
     check(b,str(f.relative_to(tree))+'!'+r.filename)
 edits=read('baseline/ar/LIVE_PATH_EDITS.tsv')
 live={r['new_path']:r for r in read('baseline/ar/LIVE_PATHS.tsv')}
 for n in need.values():
  if n in data:continue
  post=(layout/'files'/n).read_bytes()
  rows=[r for r in edits if r['file']==n]
  lines=post.decode().splitlines(keepends=True)
  shift=2 if n in {'build/BUILD_REQUIREMENTS.md','build/BUILD_SCREEN_REQUIREMENTS.md'} else 0
  ends={}
  for r in reversed(rows):
   k=int(r['line'])-1-shift
   if k>=len(lines) or r['after']not in lines[k]:print('miss',n,k,r['after']);continue
   off=lines[k].rfind(r['after'],0,ends.get(k,len(lines[k])))
   assert off>=0,(n,k)
   ends[k]=off
   lines[k]=lines[k][:off]+r['before']+lines[k][off+len(r['after']):]
  for bom in ['','\ufeff']:
   for e in ['\n','\r\n']:
    x=(bom+''.join(lines).replace('\r\n','\n').replace('\n',e)).encode()
    check(x,'LIVE_PATH_EDITS.tsv '+str(len(rows))+' tokens, line offset '+str(-shift)+', '+('LF' if e=='\n' else 'CRLF')+(' BOM' if bom else ''))
  keys=[h(post)==live[n]['sha256_after'],live[n]['sha256_before'] in need]
  assert n in data,(n,keys)
 return data,origins
if __name__=='__main__':
 data,origins=support()
 print('Exact preimages',len(data),origins)
