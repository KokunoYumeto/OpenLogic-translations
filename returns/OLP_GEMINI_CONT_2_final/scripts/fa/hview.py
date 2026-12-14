# SPDX-License-Identifier: MIT
from eh_ledger import *
def strip(s):return ' '.join(s.split())
def shorten(t,n=138):return t if len(t)<=n else t[:n-1]+'…'
def choose(i):
 h=L.commits[i-1];f=h.f
 e=L.readlines(L.EN/f);p=L.readlines(L.FA/L.mfile(f))
 x,y=L.after(h);a,b=location(h)
 en=strip(' '.join(e[x-1:y]));fa=strip(' '.join(p[a-1:b]))
 codes=L.anchors(e[x-1:y])
 exact=[v for v,l in codes if len(v)>3 and v in L.compact(fa)]
 miss=[v for v,l in codes if len(v)>3 and v not in L.compact(fa)]
 return h,exact,miss,en,fa
if __name__=='__main__':
 for w in sys.argv[1:]:
  a,*b=map(int,w.split('-'))
  for i in range(a,(b or [a])[0]+1):
   h,yes,no,en,fa=choose(i)
   print(i,shorten(h.compact(),38),('='+str(len(yes))+' '+shorten(' '.join(no),46))if (yes or no)else '',end=' ')
   if h.changed[0]<4 or not no and len(yes)>=3 and len(sys.argv)<3: print();continue
   r=L.readlines(L.FA/L.mfile(h.f));x,y=L.span(h)
   kp=(x+y)//2
   print(shorten(' '.join(r[kp-1:min(kp+1,y)]),118))
