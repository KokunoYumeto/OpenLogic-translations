# SPDX-License-Identifier: MIT
from eh_inspect import *
def inspect():
 for h in L.commits:
  i,j=L.after(h);a,b=location(h)
  m=L.readlines(L.AR/L.mfile(h.f));e=L.readlines(L.EN/h.f)
  if i<4 and h.id not in (9,10):
   print(h.id,'heading',e[i-1:j],m[i-1:j]);continue
  if 140<=h.id<=146 or h.id>=547:continue
  s=L.compact(' '.join(m[a-1:b]))
  z=L.compact(' '.join(m))
  items=L.anchors(e[i-1:j])
  missing=[v for v,k in items if len(v)>1 and v not in s]
  if missing:print(h.id,a,b,'missing',','.join(v+('*' if v in z else '') for v in missing)[:170])
if __name__=='__main__': inspect()
