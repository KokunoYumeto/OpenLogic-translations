# SPDX-License-Identifier: MIT
from pathlib import Path
import csv,sys,hashlib,re,zipfile
home=Path(__file__).resolve().parents[2]
def sha(f):
 h=hashlib.sha256()
 for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
spec={Path(p).name:(int(b.replace(',','')),s) for p,b,s in re.findall(r'\| `([^`]+\.zip)` \| ([0-9,]+) \| `([a-f0-9]{64})`',next((home/'upload').glob('21_*.md')).read_text())}
def check(paths):
 file=home/'run/records/INPUTS.tsv'
 init=not file.exists()
 with file.open('a') as f:
  if init:f.write('name\tnominal\tbytes\tsha256\tmatch\n')
  for p in paths:
   name=p.name.replace('(1).zip','.zip')
   with p.open('rb') as r:found=(p.stat().st_size,sha(r))
   print(name,found==spec[name],flush=True)
   print(p.name,name,*found,found==spec[name],sep='\t',file=f)
   assert found==spec[name],name
if __name__=='__main__':
 if sys.argv[1:]:check(map(Path,sys.argv[1:]))
 else:
  names=set(re.findall(r'\| `([^`]+\.zip)` \|',next((home/'upload').glob('21_*.md')).read_text().split('## The attachments')[1].split('## The inputs')[0]))
  files=sorted(next(x for x in (home/'upload'/n,home/'upload'/n.replace('.zip','(1).zip')) if x.exists()) for n in names)
  assert len(files)==11
  check(files)
  cp=home/'cp'
  for p in files:
   if 'FROM_CP09' in p.name:
    with zipfile.ZipFile(p) as z:z.extractall(cp)
  print((cp/'CARRY_FILE_LIST.tsv').read_text()[:500])
  rows=list(csv.DictReader((cp/'CARRY_FILE_LIST.tsv').open(),delimiter='\t'))
  parts={n:i for i,p in enumerate(sorted((home/'upload').glob('*FROM_CP09*.zip')),1) for n in zipfile.ZipFile(p).namelist()}
  for r in rows:
   p=cp/r['path']
   assert p.stat().st_size==int(r['bytes']) and parts[r['path']]==int(r['part'])
   with p.open('rb') as f:assert sha(f)==r['sha256'],p
  print(len(rows),'match',set(parts)-set(r['path'] for r in rows))
def digest(p):
 with Path(p).open("rb") as f:return sha(f)
