# SPDX-License-Identifier: MIT
from ps_proposals_history import *
import difflib,bisect,sys
er=read('src/ERRATA_FOR_RICHARD.tsv')
def show(n):
 r=er[n-1];f=r['file']
 def source(p):
  s=Path(p,f).read_text(encoding='utf-8-sig').splitlines()
  forms=[]
  for j,t in enumerate(s,1):
   for m in re.finditer(r'\$[^$\n]*\$|\\[a-zA-Z]+\{[^}]+\}|!!\{[^}]+\}',t.split('%')[0]):forms.append((re.sub(r'\s+','',m[0]),j))
  return s,forms
 if not Path('work/locale/ps',f).exists():return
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
 start=first(r['line_a699128f']) or 1
 stop=min(len(e),start+max(2,len(r['english_text_at_a699128f'])//66))
 j,k=locate(start)-1,locate(stop)+2
 print(n,r['suggested_fix'][:90],j+1,' '.join(x.strip() for x in p[max(0,j):k])[:360])
if sys.argv[1:]:
 for x in sys.argv[1:]:show(int(x))
else:
 for i,r in enumerate(er,1):
  if r['in_open_pr'].startswith('yes'):continue
  z=first(r['line_a699128f']);p=r['file']
  if not z:continue
  n=min([max(0,a-z,z-b) for a,b,k,m in old[p]]or[9999])
  if (n<=3 and re.search(r'\b(?:add|state|specify|there exists|assum|scope|closed|clause|if it|phrase|replace (?:the [a-z]+ )?word|clarif|say |empty|hypothesis|explain|insert |require|restrict|note |include|supply)',r['suggested_fix'],re.I)):print(i,r['file'].split('/')[-1],r['suggested_fix'][:95])
