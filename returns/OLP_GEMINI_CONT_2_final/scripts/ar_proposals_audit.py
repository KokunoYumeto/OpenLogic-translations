# SPDX-License-Identifier: MIT
from pathlib import Path
from functools import cache
import re,json,csv,collections
from hashlib import sha256
E=Path('trees/en')
P=Path('work/locale/ar')
O=Path('run/records/ar/proposals')
def read(p):
 with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def first(s):
 m=re.search(r'(\d+)',s)
 return int(m.group())if m else None
import difflib,bisect,sys
er=read('src/ERRATA_FOR_RICHARD.tsv')
@cache
def alignment(f):
 def source(p):
  s=Path(p,f).read_text(encoding='utf-8-sig').splitlines()
  forms=[]
  for j,t in enumerate(s,1):
   for m in re.finditer(r'\$[^$\n]*\$|\\[a-zA-Z]+\{[^}]+\}|!!\{[^}]+\}',t.split('%')[0]):forms.append((re.sub(r'\s+','',m[0]),j))
  return s,forms
 if not Path('work/locale/ar',f).exists():return
 e,a=source('trees/en');p,b=source('work/locale/ar')
 c=[(1,1)]
 for i,j,l in difflib.SequenceMatcher(None,[x[0]for x in a],[x[0]for x in b],autojunk=False).get_matching_blocks():
  c.extend((a[i+t][1],b[j+t][1])for t in range(l))
 c.append((len(e),len(p)))
 def locate(i):
  l=bisect.bisect_left(c,(i,0));m=bisect.bisect_right(c,(i,10**10))
  if l<m:return (c[l][1]+c[m-1][1])//2
  (s,x),(t,y)=c[max(0,l-1)],c[min(len(c)-1,m)]
  return round(x+(i-s)*(y-x)/(t-s)) if s!=t else x
 return e,p,locate
def window(n):
 r=er[n-1]; f=r["file"];e,p,locate=alignment(f)
 start=first(r['line_a699128f']) or 1
 stop=min(len(e),start+max(1,len(r['english_text_at_a699128f'])//70))
 a=max(1,locate(start)-1);b=min(len(p),locate(stop)+1)
 return f,start,stop,a,b
def snippet(f,a,b):return ' '.join(f"{i}:{s}" for i,s in enumerate(f,1) if a<=i<=b)
def show(n,ea=0,eb=0,aa=0,ab=0):
 r=er[n-1];f,k,l,a,b=window(n);e,p,locate=alignment(f)
 print(n,f,r["source_ids"][:32],r["suggested_fix"][:150])
 print(snippet(e,ea or k,eb or l));print(snippet(p,aa or a,ab or b))
def bview(n):
 r=er[n-1];f,k,l,a,b=window(n);e,p,locate=alignment(f)
 print(n,r["suggested_fix"][:64],''.join(t.strip()+' ' for t in p[a-1:b])[:280])
if __name__=='__main__':
 for x in sys.argv[1:]:
  if x.startswith('-'):
   lo,hi=map(int,x[1:].split(':'))
   for n in range(lo,hi+1):
    if not er[n-1]['in_open_pr'].startswith('yes'): bview(n)
  else:show(*map(int,x.split(':')))
