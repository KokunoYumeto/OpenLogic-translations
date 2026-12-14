# SPDX-License-Identifier: MIT
"""Keep each completed test pass and its own log outside the reader gate."""
from pass_notes import copy_trial
from edits import *
def archive(t,n):
 src=Path('ar_temp','tree'+str(n),t)
 p=next(src.glob('*.pdf'));out=R/'records/superseded'/('ar-before-item'+str(n))/t
 if (out/'PASS.tsv').exists():
  assert digest(p)==digest(out/p.name)
  return
 m=copy_trial(out,p,['.aux','.toc'])
 dump(out/'PASS.tsv','pdf sha256 pages log_sha256 saved_log_sha256'.split(),[m])
 print(t,n,m[1:3])
if __name__=='__main__':
 for i in range(1,6):
  for t in ('complete','complete_machrek','debug'):
   r=Path('ar_temp',f'trees-{t}-{i}.log')
   if r.exists() and any((r.parent/f'tree{i}'/t).glob('*.pdf')) and r.read_text().strip().startswith(t+' '):archive(t,i)
