# SPDX-License-Identifier: MIT
"""Read individual accepted serial changes beside their translated Arab passages."""
from eh_inspect import *
if __name__=="__main__":
 for z in sys.argv[1:]:
  if z[:1]=='-':continue
  a,*b=map(int,z.split('-'))
  for i in range(a,(b or [a])[0]+1):
   h=L.commits[i-1]
   lo,hi=L.span(h)
   src=L.readlines(L.AR/L.mfile(h.f))
   x,y=L.after(h)
   tags=h.compact()
   if h.changed[0]<=3 and i not in (9,10):
    print(i,Path(h.f).stem,tags[:70],'::',' '.join(src[:3])[:100]); continue
   parts=src[lo-1:hi]
   if '--trim' in sys.argv and len(parts)>4:
    parts=parts[(len(parts)-4)//2:(len(parts)-4)//2+4]
   print(i,Path(h.f).stem,x,str(lo)+'-'+str(hi),tags[:130], '::',' '.join(' '.join(parts).split()))
