# SPDX-License-Identifier: MIT
"""Rebuild the text of the active Pashto readers from the independent literal edit batches."""
from edits import *
p=Path(__file__).with_name('batches.txt')
batches=p.read_text().split()
for item in sys.argv[1:]:
 if item not in batches:batches.append(item)
changes={};stages={}
for item in batches:
 for r in read(D/(item+'.tsv')):
  f=r['file'];t=changes.setdefault(f,(original/f).read_text())
  s,u=[json.loads(r[name]) for name in ('before','after')]
  if r.get('offset'):j=int(r['offset'])
  else:
   assert t.count(s)==1,(item,f,r['line'],r['hunk'],s[:70])
   j=t.index(s)
  assert t[j:j+len(s)]==s and s and s!=u
  changes[f]=t[:j]+u+t[j+len(s):]
 if item=='sync/REPAIR_K':stages=changes.copy()
for file in changes:
 b=(original/file).read_bytes()
 q=changes[file].replace('\n','\r\n' if b'\r\n' in b else '\n').encode()
 for d in ['work','psreaders/complete','psreaders/debug']:
  f=Path(d,'locale/ps',file)
  if not f.is_file() and d!='work':continue
  if f.read_bytes()!=q:f.write_bytes(q)
p.write_text(''.join(s+'\n' for s in batches))
replay()
for target in ('sets','basics'):
 consumed={r['project_path_or_font'] for r in read(D/f'toolchain/INPUT_BINDING_{target}.tsv')}
 altered={r['file'] for b in batches[batches.index('sync/REPAIR_H')+1:] for r in read(D/(b+'.tsv'))}
 assert not consumed&altered,(target,consumed&altered)
 print(target,'no input changed in',len(altered),'late files')
