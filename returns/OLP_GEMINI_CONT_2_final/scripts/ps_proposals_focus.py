# SPDX-License-Identifier: MIT
from ps_proposals_history import *
import difflib,bisect,sys
er=read('src/ERRATA_FOR_RICHARD.tsv')
def sec(n,u=0,v=0,w=0):
 r=actions[n-1];f=r['source_path']
 def source(p):
  s=Path(p,f).read_text(encoding='utf-8-sig').splitlines()
  forms=[]
  for j,t in enumerate(s,1):
   for m in re.finditer(r'\$[^$\n]*\$|\\[a-zA-Z]+\{[^}]+\}|!!\{[^}]+\}',t.split('%')[0]):forms.append((re.sub(r'\s+','',m[0]),j))
  return s,forms
 e,a=source('trees/en');p,b=source('work/locale/ps')
 c=[(1,1)]
 for i,j,l in difflib.SequenceMatcher(None,[x[0]for x in a],[x[0]for x in b],autojunk=False).get_matching_blocks():
  c.extend((a[i+t][1],b[j+t][1])for t in range(l))
 c.append((len(e),len(p)))
 def locate(i):
  l=bisect.bisect_left(c,(i,0));m=bisect.bisect_right(c,(i,10**10))
  if l<m:return (c[l][1]+c[m-1][1])//2
  (s,x),(t,y)=c[max(0,l-1)],c[min(len(c)-1,m)]
  return round(x+(i-s)*(y-x)/(t-s)) if s!=t else x
 z=r.get('source_locator','').split(':',1)[-1].split(';')[0]
 start=u or first(z); stop=min(len(e), v or start+5)
 print('\n',n,r['id'],f,z)
 print(' '.join(f'{i}:{e[i-1].strip()}' for i in range(start,stop+1)))
 print(' '.join(f'{i}:{p[i-1].strip()}' for i in range(max(1,locate(start)-w),min(len(p),locate(stop)+w)+1)))
 print([(i,t['line_a699128f'],t['source_ids'][:18],t['suggested_fix'][:88])for i,t in enumerate(er,1) if t['file']==f and start-10<=(first(t['line_a699128f']) or 0)<=stop+10][:4])
for x in sys.argv[1:]:sec(*map(int,x.split(':')))
