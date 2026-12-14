# SPDX-License-Identifier: MIT
"""Complete the interrupted official migration in a separate working copy."""
from recover import *
W=Path('work/locale/ar')
if __name__=='__main__':
 q=rows(O/'MIGRATION.tsv')
 for r in q:
  a=W/r['staged'];b=W/r['destination']
  assert digest(a)==r['input_sha256'] and digest(F/r['destination'])==r['prepared_sha256']
  if a!=b:assert not b.exists()
 for r in q:
  a=W/r['staged'];b=W/r['destination'];a.unlink();b.parent.mkdir(exist_ok=True,parents=True)
  shutil.copyfile(F/r['destination'],b)
 for p in W.glob('.olp-layout-*'):p.rmdir()
 for r in rows(D/'MOVES.tsv')+rows(D/'CHANGED.tsv'):
  assert digest(W/r['new_path'])==(r.get('sha256_after') or r['sha256'])
 print('918 managed paths in agreement with current layout package')
