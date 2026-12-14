# SPDX-License-Identifier: MIT
"""Locate known November variants relative to the nearest accepted English and proposal blocks."""
from sync_rows import *
import difflib,bisect
psfile=WORK/'restored'
resolved=False
@functools.cache
def anchors(s):
 pattern=r'(?<!\\)\$(?:\\.|[^$]){1,400}?\$|\\(?:begin|end|ollabel|label|cite[a-z]*|olimport|olref|olfileid|iftag|iftrue|tagitem|tagprob|oliflabeldef)(?:\[[^\]]*\])*\{[^}]+\}|!![a-zA-Z]*\{[^}]+\}|\\[a-zA-Z]+|\\\[|\\\]|[0-9]{2,}'
 # Prevent exponential backtracking at an unmatched final delimiter in the integrated manuscripts.
 if resolved:pattern=pattern.replace(r'[^$]',r'[^$\\]')
 m=re.finditer(pattern,s)
 idx=[-1]+[i.start() for i in re.finditer('\n',s)]
 return [(re.sub(r'[~\s]','',t.group()).replace('{}',''),bisect.bisect(idx,t.start())) for t in m]
@functools.cache
def pairs(f,ps=PS):
 a,b=readfile(EN/f),readfile(ps/f)
 p,q=anchors(a),anchors(b)
 links=[(1,1)]
 for i,j,k in difflib.SequenceMatcher(None,[x[0] for x in p],[x[0] for x in q],autojunk=False).get_matching_blocks():
  links.extend((p[i+d][1],q[j+d][1]) for d in range(k))
 return links+[(len(a.splitlines()),len(b.splitlines()))]
def interpolate(ab,x):
 i=bisect.bisect_left(ab,(x,0));j=bisect.bisect_right(ab,(x,10**10))
 if i<j:return round((ab[i][1]+ab[j-1][1])/2)
 (u,p),(v,q)=ab[max(0,i-1)],ab[min(i,len(ab)-1)]
 return p if u==v else round(p+(q-p)*(x-u)/(v-u))
def en2ps(f,i,ps=PS):return interpolate(pairs(f,ps),i)
def ps2en(f,i,ps=PS):return interpolate([(b,a) for a,b in pairs(f,ps)],i)
P=collections.defaultdict(list);A=collections.defaultdict(list)
for path in sorted(Path('inputs/open_pr_diffs').glob('*.diff'))+[next(Path('inputs/english').glob('*.diff'))]:
 tbl=A if path.name.startswith('DIFF') else P
 n=0
 for block in path.read_text().split('diff --git ')[1:]:
  f=block.splitlines()[0].split(' b/',1)[-1]
  for h in re.split('^@@ ',block,flags=re.M)[1:]:
   n+=1
   ls=h.splitlines()
   i,j=map(int,re.match(r'-(\d+)(?:,\d+)? \+(\d+)',ls[0]).groups())
   old=[];new=[];snips=[];idx=j if tbl is A else i
   for s in ls[1:]:
    if s.startswith(('+','-')):
     (old if s[0]=='-' else new).append(s[1:]);snips.append(idx)
    if s[:1] in (' ',('+' if tbl is A else '-')):idx+=1
   key='A'+str(n) if tbl is A else path.stem[3:]+'-'+str(n).zfill(2)
   tbl[f].append((min(snips),max(snips),key,'\n'.join(old),'\n'.join(new)))
def nearest(t,f,ln):
 return min(t[f],key=lambda h:max(0,h[0]-ln,ln-h[1]),default=(10000,10000,'','',''))
def getloc(i,ps=PS):
 t=tri[i]; f=t['file'];r=rows[i-1];p=readfile(ps/f)
 for k in ('new','old'):
  for s in split(r[k]):
   if p.count(s)==1:
    a=p.index(s);return p[:a].count('\n')+1
 return 0
def show(i):
 t=tri[i];f=t['file'];r=rows[i-1]; ln=getloc(i); x=ps2en(f,ln) if ln else 0
 a=nearest(A,f,x); p=nearest(P,f,x)
 ns,os=split(r['new']),split(r['old'])
 flags=''.join(('n' if len(ns)!=len(os) else '', 'd' if any(readfile(PS/f).count(s)!=1 for s in ns) else '', 'h' if all(norm(s) in norm(readfile(EN/f)) for s in ns) else ''))
 def fmt(d):return d[2]+':'+str(max(0,d[0]-x,x-d[1])) if d[2] else '-'
 return [str(i),t['triage'][0],f.split('/')[-1][:-4],str(ln),str(x),fmt(a),fmt(p),flags or '-',r['evidence'].replace('Automatic occurrence audit: ','')[:100]]
if __name__=='__main__':
 t=[show(i) for i in tri if i>121 and tri[i]['triage'] in ('STILL_NEW','UNCLEAR')]
 (WORK/'map.tsv').write_text('\n'.join('\t'.join(s) for s in t)+'\n')
