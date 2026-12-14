# SPDX-License-Identifier: MIT
"""Locate the November changes on the release tree. Cross-links to earlier work use only the common English change identifiers, never translation verdicts."""
from sync_map import *
import math
W=Path('work/locale/ar')
D=OUT.parent
english_guide={v['change_id']:(v['file'],v['english_lines'],[k for k in v['related_hunks'].split() if not k.startswith('N')]) for v in read(D.parent/'ps/sync/PROPAGATION.tsv')}
g={x['hunk']:x for x in read(D/'proposals/OPEN_PR_HUNKS_ar.tsv')}|{'A'+x['id']:x for x in read(D/'hunks/CUMULATIVE.tsv')}|{'N'+x['row']:x for x in read(D/'proposals/CARRIED_NON_PR.tsv')}
u={int(r['row']):r for r in read(OUT/'U_review.tsv')}
def span(s):
 x=[int(t) for t in re.findall(r'[0-9]+',s)];return (x[0],x[-1])if x else (0,0)
def spanof(d):return span(d.get('English_lines') or d['english_lines'])
def aspan(d):return span(d.get('edition_lines') or d['arabic_lines'])
def tex(s):return re.sub(r'[\s~]','',norm(s))
def stem(s):return s[:-1] if s.endswith('s')and len(s)>4 else s
def tokens(s):
 skip=set('the a an this with any or that but and clause for only same there two use used have has had existing actual instead name first uses case letter both their not already gives they from english arabic corrected wording target corresponding change does just make definition after source accepted new added retain title introductory already form proposition these name existing when reads passage translation section rendering without automatic audit occurrence'.split())
 return set(stem(x) for x in re.findall(r'\w{2,}',s.lower()) if x not in skip)
def block(base,f,x,y):return '\n'.join(readfile(base/f).splitlines()[x-1:y])
idx=collections.defaultdict(list)
for k,v in g.items():
 f=v['file']
 if not f.startswith('content/'):continue
 a,b=spanof(v);p,q=aspan(v)
 if not a:continue
 src=block(EN,f,a,b);ar=block(W,f,p,q)
 add=next((s[4] for s in P[f]+A[f] if s[2]==k),'')
 idx[f].append((a,b,k,v['reason'],tokens(' '.join([v['reason'],src,ar,add])),tex(ar),tex(src),tex(add)))
def locate(i):
 r=rows[i-1];f=r['path'];e=r['evidence'];pf,orig,keys=english_guide[r['change_id']]
 assert pf==f
 x,y=span(orig)
 loc=[]
 for frag in split(r['new'])+split(r['old'])+([e] if not r['new'] else []):
  if len(frag)<4:continue
  for base in [W,AR,EN]:
   t=readfile(base/f)
   if t.count(frag)!=1:continue
   p=t[:t.index(frag)].count('\n')+1;q=p+frag.count('\n')
   if base!=EN:p,q=ar2en(f,p,base),ar2en(f,q,base)
   if p>0:loc.append((p,q))
   break
 loc=list(dict.fromkeys(loc))
 table=idx[f];freq=collections.Counter(w for entry in table for w in entry[4]);words=tokens(e+' '+r['old']+' '+r['new'])
 out=[]
 for a,b,k,why,terms,ar,en,add in table:
  sim=sum(1+math.log((1+len(table))/(1+freq[w])) for w in words&terms)
  proximity=min((max(0,a-q,p-b)for p,q in loc),default=10000)
  bonus=(4 if k in keys else 0)+(1 if k in keys[:1] else 0)
  bonus+=8 if k.startswith('A') and tri[i]['triage']=='ACCEPTED_COMMENT' else 0
  bonus+=9 if k.startswith('A') and tex(r['new']) and tex(r['new']) in en else 0
  bonus+=8 if tex(e) and tex(e) in ar else 0
  if a<=4:bonus+=15 if re.search(r'metadata|header|% (Section|Chapter|Part)|file id|file identifier',r['new'][:36]+' '+e) else -6
  out.append((round(sim+80/(1+proximity/2)+bonus,2),k,a,b,why))
 out.sort(reverse=True)
 return loc,out,x,y,keys
if __name__=='__main__':
 T=[]
 for i in range(122,1566):
  if i in u:continue
  r=rows[i-1];loc,o,x,y,k=locate(i)
  top=o[0];gap=top[0]-(o[1][0] if len(o)>1 else -1000)
  tags=[]
  if not k:tags.append('no')
  if k and top[1] not in k:tags.append('diff')
  if len(o)>1 and gap<2:tags.append('low')
  if loc and min(max(0,top[2]-q,p-top[3])for p,q in loc)>3:tags.append('far')
  if not loc and top[0]<6 and len(o)>1:tags.append('weak')
  T.append(dict(row=i,flags='.'.join(tags),file=Path(r['path']).stem,loc=str(loc),old=' '.join(k),best=top[1],score=top[0],gap='%.1f'%gap,source=r['evidence'][:180].replace('\n',' '),target=top[-1]))
 print(len(T),collections.Counter(t['flags'] for t in T))
 write(WORK/'choices.tsv',T)
