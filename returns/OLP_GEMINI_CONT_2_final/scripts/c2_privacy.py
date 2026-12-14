# SPDX-License-Identifier: MIT
"""Look for a literal machine directory or full address in new textual evidence.
Reports use line numbers and summary categories, never the matched string.
The stage scan separately checks release payloads and every nested member.
"""
from pathlib import Path
from collections import Counter
import re,sys,csv,hashlib
from restore_c2 import sha,rows
PRIOR={r['path']:r['sha256'] for r in rows(Path('cp/CARRY_FILE_LIST.tsv'))}
R=Path('run')
patterns={
 'machine':re.compile(rb'''(?i)(?:/(?:workspace/scratch|home/[^/]+|root/(?:[a-z]+[_-])?\w+|mnt/data|users/[^/]+)/|[a-z]:[\\/]+(?:users|interlanguage-production|program files|documents and settings)[\\/]+)'''),
 'address':re.compile(rb'''(?i)(?<![\w+.-])[a-z0-9][\w+.%-]{0,62}@[a-z0-9](?:[.a-z0-9-]{0,222}[.])[a-z]{2,15}\b''')
}
def check():
 counts=Counter(); issues=[]
 for p in sorted(R.rglob('*')):
  if not p.is_file() or '__pycache__' in p.parts or p.suffix in {'.png','.jpg','.webp','.zip','.otf','.ttf','.gz','.pdf','.pyc'}:continue
  n=p.relative_to(R).as_posix()
  if n.startswith('releases/') and n.split('/')[2] in {'repo','assets'}:continue
  if n in ('records/GENERIC_PRIVACY.tsv','FILE_LIST.tsv'):continue
  if n in PRIOR and sha(p)==PRIOR[n]:continue
  if n in ('CHECKS.tsv','CHECK_EVENTS.tsv','REPAIR.tsv','ENGLISH_FINDINGS.tsv'):start=(Path('cp')/n).stat().st_size
  else:start=0
  with p.open('rb')as f:
   f.seek(start)
   if b'\0' in f.read(500):continue
   f.seek(start)
   counts['text_files']+=1
   for i,line in enumerate(f,1):
    for kind,rx in patterns.items():
     if rx.search(line):issues.append((n,kind,i))
 print(counts,len(issues),'review flags')
 print(Counter((n,k) for n,k,i in issues).most_common(22))
 if issues:
  for n,k,i in issues[:7]:print(n,k,i)
  raise SystemExit(1)
 q=R/'records/GENERIC_PRIVACY.tsv'
 q.write_text('changed_texts\taddresses\tlocal_profile_paths\tscope\n'+str(counts['text_files'])+'\t0\t0\tNew text evidence, regenerated reports, scripts, append-only suffixes and guides outside the separately gated release trees and assets.\n')
if __name__=='__main__':check()
