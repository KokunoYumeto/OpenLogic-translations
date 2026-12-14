# SPDX-License-Identifier: MIT
"""Display selected English changes and their matched classical Arabic passages."""
from eh_ledger import *
def show(id,full=False):
 h=L.commits[id-1];m=L.readlines(L.AC/L.mfile(h.f));e=L.readlines(L.EN/h.f)
 a,b=location(h);x,y=L.after(h)
 if not full:a,b=L.span(h)
 print('===',id,Path(h.f).stem,x,y,'->',a,b,h.compact()[:170])
 if full:
  for j in range(x,y+1):print('EN',j,e[j-1])
 for j in range(a,b+1):print(j,L.native(m[j-1]))
if __name__=='__main__':
 for z in sys.argv[1:]:
  if not z[0].isdigit():continue
  a,*b=map(int,z.split('-'))
  for k in range(a,(b or [a])[0]+1):show(k,'--full' in sys.argv)
