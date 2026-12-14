# SPDX-License-Identifier: MIT
import sys
sys.path.insert(0,'run/scripts')
from fa_proposals_view import *
g=read(O.parent/'structure/phase2/CANDIDATES.tsv')
def gf(i):return next(x['file']for x in g if int(x['case'])==i)
def view(i,en='',fa='',related=False):
 f=gf(i)
 print(i,Path(f).stem)
 if related:print([(j,x['en'],x['suggested_fix'][:165])for j,x in enumerate(er,1)if x['file']==f])
 if en:print(lines(E,f,en))
 if fa:print(lines(P,f,fa))
def snip(i,n=0):
 f=gf(i)
 print(i,Path(f).stem)
 for ed,p in [('en',E),('fa',P)]:
  z=[int(z['line'])for z in g if int(z['case'])==i and z['side']==ed and z['source']=='review']
  print(ed,' '.join(str(x)+':'+doc(p,f)[x-1].strip()for x in sorted(set(l+j for l in z for j in range(-n,n+1)))))
def old(i,pre=0,post=0):
 x=findings[i-1];f='content/'+x['file'];e=x['line']
 print(i,f,e,x['correction'][:120]);print(lines(E,f,e,pre));print(lines(P,f,mapped(f,e,post)))
if __name__=='__main__':
 for a in sys.argv[1:]:
  if ':'in a:
   i,e,p=a.split(':');view(int(i),e,p,True)
  else:snip(int(a))
