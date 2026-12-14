# SPDX-License-Identifier: MIT
"""Assert the append-only contract, valid status words and exact event pairing."""
from events import *
from collections import Counter
r=Path('cp')
checks=[]
for n in ('CHECKS.tsv','CHECK_EVENTS.tsv','REPAIR.tsv','ENGLISH_FINDINGS.tsv'):
 base=r/n;current=R/n
 with base.open('rb') as oldfile,current.open('rb') as newfile:
  a=hashlib.sha256()
  for b in iter(lambda:oldfile.read(1048576),b''):
   assert newfile.read(len(b))==b,n
   a.update(b)
  checks.append((n,a.hexdigest(),base.stat().st_size,current.stat().st_size))
z=read(R/'CHECKS.tsv');y=read(R/'CHECK_EVENTS.tsv')
m=[q for q in z if q['id'].startswith('c2-')]
e=[q for q in y if q['statement_id'].startswith('c2-')]
assert [q['id']for q in m]==[q['statement_id'] for q in e]
assert len(m)==len({q['id']for q in m})
assert all(q['who']==who for q in e)
assert all(q['result'] in ('pass','fail','pending','finding') for q in z)
assert all(q['reason'].strip() and q['evidence'].strip() for q in m)
assert all(q['result']!='pending' for q in m)
print('New checks',len(m),'events',len(e),Counter(q['result']for q in m))
print('Inherited total',len(z)-len(m),'pending inherited',sum(q['result']=='pending' for q in z))
write(D/'LEDGER_PREFIXES.tsv','file prior_sha256 prior_bytes current_bytes',checks)
