# SPDX-License-Identifier: MIT
"""Review sheets for PRs 478 through 481 on the Pashto working copy."""
import pr_map as p
from sync_rows import *
W=Path('work/locale/ps')
p.MR=W
base=OUT.parent/'proposals'
def records():
 for k,h in p.H.items():
  if k[:3] not in ['478','479','480','481']:continue
  ix,path,a,b,l,r,status,pre,post,en,ps=p.evidence(h)
  yield dict(id=ix,file=path,en_lines=f'{a}-{b}',ps_lines=f'{l}-{r}',match=status,old=pre,new=post,en=en,ps=ps)
def review(num,x,y,limit=200):
 for d in records():
  k=d['id']
  if int(k[:3])==num and x<=int(k[4:])<=y:
   ps=d['ps'];en=d['en'];print(k[4:],Path(d['file']).stem,d['en_lines'],d['ps_lines'],d['match'][0],d['old'][:68],'>',d['new'][:55])
   print(ps if len(ps)<limit else ps[:limit//2]+' ... '+ps[-limit//2:])
def emit():
 obs={};rows=[]
 for num in range(478,482):
  for line in (base/f'PR{num}_notes.txt').read_text().splitlines():
   ix,txt=line.split(' ',1);obs[f'{num}-{ix}']=txt
 for d in records():
  rows.append(dict(id=d['id'],file=d['file'],en_lines=d['en_lines'],ps_lines=d['ps_lines'],match=d['match'],observation=obs[d['id']]))
 assert len(rows)==len(obs)==230
 write(base/'PR478_481.tsv',rows)
if __name__=='__main__':
 if sys.argv[1:]:review(*map(int,sys.argv[1:]))
 else:emit()
