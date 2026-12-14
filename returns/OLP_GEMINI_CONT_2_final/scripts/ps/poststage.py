# SPDX-License-Identifier: MIT
"""Independent cross-check of the files for distribution without using the staging adapter."""
from edits import *
from zipfile import ZipFile
from collections import Counter
from pathlib import PurePosixPath
L=R/'releases/ps'
s=json.loads((L/'DRYRUN_SUMMARY.json').read_text())
assert s['tag']==(L/'RELEASE_TAG.txt').read_text().strip()
assert (L/'RELEASE_DOSSIER.md').is_file()
a=L/'assets'
sums=(a/'SHA256SUMS.txt').read_text().splitlines()
assert len(sums)==2
for line in sums:
 h,n=line.split()
 assert digest(a/n)==h
files={x['path']:(x['sha256'],int(x['bytes'])) for x in read(L/'FILE_LIST.tsv')}
seen=set()
with ZipFile(a/sums[1].split()[1]) as z:
 assert z.comment.decode()==s['commit_sha']
 for x in z.infolist():
  if x.is_dir():continue
  f=PurePosixPath(x.filename)
  assert not f.is_absolute() and '..' not in f.parts
  n='/'.join(f.parts[1:])
  assert n in files and n not in seen,n
  with z.open(x) as src:h=hashlib.file_digest(src,'sha256').hexdigest()
  assert (h,x.file_size)==files[n]
  seen.add(n)
assert seen==set(files)
for q in [L/'ENGLISH_HUNKS_ps.tsv',L/'PROPAGATION.tsv',L/'OPEN_PR_HUNKS_ps.tsv',L/'UNCLEAR.tsv',L/'ENGLISH_ERRATA.tsv']:
 rows=read(q)
 assert len(set(x['reason'] for x in rows))==len(rows),q
 print(q.name,len(rows))
hunks={r['hunk']:r for r in read(L/'OPEN_PR_HUNKS_ps.tsv')}
for q in ['CARRIED_NON_PR.tsv','ENGLISH_ERRATA.tsv','PASSAGES.tsv','OPEN_PR_PASSAGES_ps.tsv']:
 for r in read(L/q):
  if q.startswith("OPEN_PR"):r={**hunks[r["hunk"]],**r}
  for lang,tree in [('english',EN),('pashto',root)]:
   if not r.get(lang+'_lines'):continue
   l,h=[int(k) for k in r[lang+'_lines'].split('-')]
   p=tree/r['file']
   passage='\n'.join(p.read_text(encoding='utf-8-sig').splitlines()[l-1:h])
   assert passage==r[lang],(q,p,l,h)
print('Source archive inventory and bilingual passages verified',len(seen),s['staged_utc'])
