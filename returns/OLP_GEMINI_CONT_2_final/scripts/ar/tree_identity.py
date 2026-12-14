# SPDX-License-Identifier: MIT
"""Verify exact review images before binding the earlier descriptions to a later log and PDF."""
from edits import *
from pages import pdfpaths
from tree_views import old
import shutil,subprocess
def examine(t):
 src,base,b=pdfpaths(t)
 z={int(x['page']):x for x in read(D/'comparison'/(t+'.tsv'))}
 qed=D/'structure/qed'/t;prior=old/'records/structure/qed'/t
 now=[x for x in read(qed/'QED.tsv')if x['decision']!='left-clear'];data=[]
 for q,p in zip(now,read(prior/'QED_REVIEW.tsv'),strict=True):
  n,k=int(p['page']),int(p['marker'])
  assert (n,k)==(int(q['page']),int(q['marker'])) and p['verdict']=='pass'
  nm=f'closeups/page-{n:04d}-mark-{k:02d}.png'
  assert digest(qed/nm)==digest(prior/nm),(n,k)
  data.append([t,n,k,digest(prior/nm),digest(qed/nm),q['sha256']])
 dump(qed/'QED_DETAIL_MATCH.tsv','target page marker prior_sha256 sha256 pdf_sha256'.split(),data)
 shutil.copyfile(prior/'QED_REVIEW.tsv',qed/'QED_REVIEW.tsv')
 for stem,cmd in [('PROOFTREES','prooftrees'),('WIDTH','width_review')]:
  fn=f'{stem}_{t}.tsv';r=read(old/'records'/fn)
  text=[]
  for row in r:
   n=int(row['physical_page'])
   assert z[n]['comparison']=='identical at both sizes'
   assert digest(b/f'detail/{n:04d}.png')==digest(old/'builds'/t/f'detail/{n:04d}.png')
   text.append(str(n)+' '+row['observations'])
  subprocess.run([sys.executable,'-B',str(Path(__file__).with_name(cmd+'.py')),t],input='\n'.join(text),text=True,check=True)
  for before,after in zip(r,read(D/fn),strict=True):
   assert all(before[key]==after[key]for key in before if key not in ('pdf_sha256','log_line'))
 print(t,len(data),'unchanged enlarged marks and',len(r),'proof observations rebound')
if __name__=='__main__':examine(sys.argv[1])
