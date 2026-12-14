# SPDX-License-Identifier: MIT
"""Read the pinned English, open PRs, rule list and Classical Arabic historical leads. Locate comparisons, never assign an edit solely on a filename match."""
from pathlib import Path
from functools import cache
from collections import defaultdict,Counter
from hashlib import sha256
import csv,re,json,difflib,bisect,sys
E,P=Path('trees/en'),Path('work/locale/ar-classical')
T=Path('trees/ar-classical')
O=Path('run/records/ar-classical/proposals')
R=Path('trees/ar/evidence/sync-20261130')
D=Path('src/ar-classical/PROPOSED_CORRECTIONS_CARRIED_DRAFT.tsv')
X=T/'PROPOSED_CORRECTIONS_CARRIED.tsv'
def read(p):
 with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,fields,rows):
 with (O/p).open('w',encoding='utf-8',newline='')as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(fields.split());w.writerows(rows)
def h(s):return sha256(s.encode()).hexdigest()
def dig(p):return sha256(Path(p).read_bytes()).hexdigest()
def flat(s):return re.sub(r'\s+',' ',s).strip()
def rng(a,b):return str(a)if a==b else str(a)+'-'+str(b)
def bound(x):
 r=x.split('-');return int(r[0]),int(r[-1])
def interval(a,b):return max(0,bound(b)[0]-bound(a)[1],bound(a)[0]-bound(b)[1])
def first(s):
 m=re.search(r'\d+',s);return int(m[0])if m else 0
@cache
def doc(p,f):
 return (p/f).read_text(encoding='utf-8-sig').splitlines()
def loc(p,f,span):
 a,b=bound(span)
 d=doc(p,f); assert 1<=a<=b<=len(d),(str(p),f,span)
 return '\n'.join(d[a-1:b])
def undo(s):
 s=re.sub(r'\{\\OLId\{(latin-looped|latin-ordinary|greek-variable)\}\{(\w+)\}\}',lambda m:('\\' if m[1]=='greek-variable'else '')+m[2],s)
 s=re.sub(r'\\OLId\{(latin-looped|latin-ordinary|greek-variable)\}\{(\w+)\}',lambda m:('\\' if m[1]=='greek-variable'else '')+m[2],s)
 s=re.sub(r'\{\\OLMathNumeral\{(\d)\}\}',r'\1',s)
 return re.sub(r'\\OL(?:MathNumeral|ClassicalDigits)\{(\d+)\}',r'\1',s)
def pieces(s):
 s=undo(s)
 return [re.sub(r'[\s~]','',m[0])for m in re.finditer(r'\$[^$\n]+\$|\\(?:begin|end|ollabel|olref|olimport|label|tagitem|iftag|cite|item|indcase|AxiomC|RightLabel|LeftLabel)(?:\[[^\]]+\])*(?:\{[^}\n]*\})?|\\[\[\]]|!![a^]*\{[^}]+\}',s)]
@cache
def align(f):
 def feats(d):
  return [(frm,j)for j,t in enumerate(d,1)for frm in pieces(t.split('%')[0])]
 e,p=doc(E,f),doc(P,f);x,y=feats(e),feats(p)
 a=[(1,1)]
 for i,j,k in difflib.SequenceMatcher(None,[v[0]for v in x],[v[0]for v in y],autojunk=False).get_matching_blocks():
  a.extend((x[i+l][1],y[j+l][1])for l in range(k))
 a.append((len(e),len(p)))
 def pos(n,end=False):
  l=bisect.bisect_left(a,(n,0));u=bisect.bisect_right(a,(n,10**9))
  if l<u:return a[u-1 if end else l][1]
  i,k=a[max(0,l-1)];j,m=a[min(len(a)-1,u)]
  return max(1,min(len(p),round(k+(n-i)*(m-k)/(j-i)) if j!=i else k))
 return pos
def mapped(f,x,pad=0):
 a,b=bound(x);fn=align(f)
 return rng(max(1,fn(a)-pad),min(len(doc(P,f)),fn(b,True)+pad))
def fit(f,a,b):
 return rng(max(1,min(a,len(doc(E,f)))),max(1,min(max(a,b),len(doc(E,f)))))
def locate(f,start,s):
 d=doc(E,f)
 probe=flat(s)
 if probe:
  alltext='\n'.join(d)
  pat=re.compile(r'\s+'.join(map(re.escape,probe.split())))
  choices=[(alltext.count('\n',0,x.start())+1,alltext.count('\n',0,x.end())+1)for x in pat.finditer(alltext)]
  if choices:return rng(*min(choices,key=lambda q:abs(q[0]-start)))
 return fit(f,start,start+max(0,len(s)//72))
def bag(s):
 s=undo(s)
 return Counter(re.sub(r'[\s~،.,]','',w)for w in re.findall(r'\$[^$\n]+\$|\\[A-Za-z]+(?:\[[\w:*.-]+\])*(?:\{[\w:!.*-]+\})?|!![a^]*\{[^}]+\}',s))
def changed(f,en,ac,minus,plus):
 old,new,a,b=map(bag,[minus,plus,loc(E,f,en),loc(P,f,ac)])
 return sorted((new-old)&(b-a)),sorted((old-new)&(a-b))
er=read('src/ERRATA_FOR_RICHARD.tsv')
draft=read(D);prior=read(X)
units={a['unit']:a['path']for a in read(T/'STATUS.tsv')}
applied=read(R/'ENGLISH_ERRATA_CARRIED.tsv')
findings=read(R/'ENGLISH_ERRATA_NEW.tsv')
assert len(er)==1297 and len(draft)==1139 and len(prior)==603 and len(units)==722
assert [x['number']for x in read('src/UPSTREAM_PRS_20261213.tsv')if x['state_13_dec_2026']=='OPEN']==[f'#{i}'for i in range(470,485)]
def patch(i):
 lines=Path(f'src/updated/open_pr_diffs/PR_{i}.diff').read_text(encoding='utf-8-sig').splitlines()
 hunks=[]
 for j,t in enumerate(lines):
  if t.startswith('+++ b/'):f=t[6:]
  if not t.startswith('@@ '):continue
  start,n,start2,l=re.match(r'@@ -(\d+),?(\d*) \+(\d+),?(\d*) @@',t).groups()
  start,n,start2,l=int(start),int(n or 1),int(start2),int(l or 1)
  old=[];add=[];rem=[];a=b=0;cc=[]
  for line in lines[j+1:]:
   if line.startswith(('@','diff --git')):break
   if not line or line.startswith('\\ No newline'):continue
   if line[0]!='+':old.append(line[1:])
   if line[0]=='-':rem.append(line[1:]);cc.append(start+a)
   if line[0]=='+':add.append(line[1:]);cc.append(start+a)
   a+=line[0]!='+';b+=line[0]!='-'
  assert (a,b)==(n,l),(i,j,f,a,b,n,l)
  span=fit(f,start,start+n-1)
  oldtext='\n'.join(old)
  exact=loc(E,f,span)==oldtext
  if not exact:span=locate(f,start,oldtext)
  hkey=f'{i}-{len(hunks)+1:02}'
  selected=fit(f,min(cc),min(start+n-1,max(cc)))
  hunks.append((hkey,dict(file=f,en=span,ac=mapped(f,span,1),old='\n'.join(rem),new='\n'.join(add),body=oldtext,raw=start,exact=exact,affected=selected)))
 return hunks
H=dict(pair for i in range(470,485)for pair in patch(i))
assert len(H)==915
byfile=defaultdict(list)
for k,v in H.items():byfile[v['file']].append(k)
err=defaultdict(list)
for i,r in enumerate(er,1):
 f=r['file'];en=locate(f,first(r['line_a699128f']),r['english_text_at_a699128f'])
 r.update(en=en,ac=mapped(f,en,2))
 err[f].append(i)
@cache
def score(s,t):
 return difflib.SequenceMatcher(None,flat(s),flat(t),autojunk=False).ratio()
def lead(r):
 f=r['file_and_line'].split(':')[0]
 p=r['proposal'];x=r['english_a699128f']
 candidates=[k for k in byfile[f]if k.split('-')[0] in re.findall(r'#(\d+)',p)]
 if candidates:
  def quality(k):
   h=H[k]
   return max(score(x,h['old']),score(x,h['body']),float(bool(flat(x))and flat(x)==flat(h['old'])))
  chosen=max(candidates,key=quality)
  return chosen,' '.join(candidates),round(quality(chosen),4)
 if err[f]:
  options=[i for i in err[f]if p in er[i-1]['source_ids'].split(', ')] or err[f]
  k=max(options,key=lambda i:score(x,er[i-1]['english_text_at_a699128f']))
  return 'E'+str(k),' '.join('E'+str(q)for q in options),round(score(x,er[k-1]['english_text_at_a699128f']),4)
 return '','',0
def checkpoint():
 O.mkdir(exist_ok=True,parents=True)
 rows=[]
 for k,v in H.items():
  f,en,ac=v['file'],v['en'],v['ac'];a,b=changed(f,en,ac,v['old'],v['new'])
  rows.append((k,f,en,ac,'exact'if v['exact']else 'needs comparison',h(loc(E,f,en)),h(loc(P,f,ac)),h(v['old']),h(v['new']),len(a),len(b)))
 write('OPEN_HUNK_LOCATORS.tsv','hunk file en_lines ac_search_window context en_sha256 ac_sha256 removed_sha256 added_sha256 distinct_added_tokens distinct_missing_tokens',rows)
 rows=[]
 for i,v in enumerate(er,1):
  f,en,ac=v['file'],v['en'],v['ac']
  near=' '.join(k for k in byfile[f] if interval(H[k]['en'],en)<=2)
  rows.append((i,f,en,ac,v['in_open_pr'],near,h(loc(E,f,en)),h(loc(P,f,ac))))
 write('ERRATUM_LOCATORS.tsv','record file en_lines ac_search_window pr_status nearby_hunks en_sha256 ac_sha256',rows)
 rows=[]
 for i,v in enumerate(draft,1):
  k,options,q=lead(v);f=v['file_and_line'].split(':')[0]
  u=H.get(k) if not k.startswith('E')else er[int(k[1:])-1]
  rows.append((i,f,v['proposal'],k,options,q,u['en']if u else '',u['ac']if u else '',h(v['english_a699128f']),h(v['edition_rendering'])))
 write('DRAFT_LOCATORS.tsv','draft_row file proposal suggested_locator candidate_locators text_overlap en_lines ac_search_window draft_english_sha256 draft_comment_sha256',rows)
 print('Draft locators',len(rows),'unmatched',sum(not x[3]for x in rows),'full overlaps',sum(x[5]==1 for x in rows))
 paths=[D,X,Path('src/updated/open_pr_diffs/HEADS.tsv'),R/'ENGLISH_ERRATA_CARRIED.tsv',R/'ENGLISH_ERRATA_NEW.tsv',R/'PROPAGATION.tsv',Path('src/ar-classical/layout/ar-classical/CONTENT_CHANGES.tsv'),Path('src/ERRATA_FOR_RICHARD.tsv'),Path('src/UPSTREAM_PRS_20261213.tsv')]
 obs=[[str(p),len(read(p)),dig(p)]for p in paths]
 for i in range(470,485):
  p=Path(f'src/updated/open_pr_diffs/PR_{i}.diff')
  obs.append([str(p),sum(k.startswith(str(i)+'-')for k in H),dig(p)])
 write('COMPARISON_INPUTS.tsv','path rows_or_hunks sha256',obs)
 print('Hunks',len(H),'raw contexts differing',sum(not v['exact']for v in H.values()),'Errata',len(er))
if __name__=='__main__':checkpoint()
