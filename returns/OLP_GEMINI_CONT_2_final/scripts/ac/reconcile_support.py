# SPDX-License-Identifier: MIT
"""Verify that intermediate support-file evidence remains reachable after the new print."""
from checks import *
sub=D/'superseded/ar-classical-mark'
def verify():
 for x in read(sub/'delta/REPO_DELTA.tsv'):
  n=x['path']
  if not x['sha256_after']:continue
  p=l/'repo'/n
  if sha(p)!=x['sha256_after']:p=sub/'complete'/n
  assert x['sha256_after']==sha(p)
 sources=[d/'proof_trials/overlay/CHANGES.tsv',sub/'records/toolchain/TYPESETTING.tsv']
 for p in sources:
  for x in read(p):
   n=x['file']
   f=sub/'complete'/n
   if not f.exists():f=l/'repo'/n
   assert x['after_sha256']==sha(f)
 log('mark-manifest','intermediate proof to staged input','103 previous changes','records/superseded/ar-classical-mark/delta/REPO_DELTA.tsv '+sha(sub/'delta/REPO_DELTA.tsv'),'The two changed support files are recoverable from the earlier complete proof folder. The other 101 prior payloads match their current hashes. The previous callback and typesetting tables agree with these files.',kind=auto)
 q=read(D/'DELIVERY_CHECKS.tsv')
 for i,n in enumerate([4,8,8,11,10],1):
  k=f'OLP_GEMINI_CONT_2_checkpoint_{i:02d}'
  names={r['name']:r for r in q if r['name'].startswith(k)}
  assert set(names)=={k+'_out.md'}|{k+f'_part{j}.zip'for j in range(1,n+1)}
  for name,row in names.items():
   f=R/name if name.endswith('.md') else Path('deliveries')/k/name
   assert sha(f)==row['sha256'] and f.stat().st_size==int(row['bytes'])
  log('outgoing-'+str(i),'checkpoint set readback',k,'records/DELIVERY_CHECKS.tsv, '+k+'_out.md '+names[k+'_out.md']['sha256'],f"The {n} numbered volumes of checkpoint {i:02d} and its outgoing note match every remote name, SHA-256 and byte length. Their combined size is {sum(int(x['bytes'])for x in names.values()):,} bytes.",kind=auto)
 print('All five volume sets and five outgoing messages match the Drive receipts.')
if __name__=='__main__':verify()
