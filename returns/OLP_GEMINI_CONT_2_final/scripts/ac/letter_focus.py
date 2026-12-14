# SPDX-License-Identifier: MIT
"""Find the lowest-density aligned prose in each flagged unit. Display only concern windows."""
from letters import *
from eh_link import locate
data=list(csv.DictReader(open('run/records/ar-classical/structure/base/NORMAL_LETTERS.tsv'),delimiter='\t'))
flag={int(r['index']):r['file'] for r in data if r['index']}
flag[137]='content/intuitionistic-logic/introduction/bhk-interpretation.tex'
def paragraphs(s):
 seq=[]
 for m in re.finditer(r'(?ms)\S.*?(?=\n\s*\n|\Z)',s):
  a=s.count('\n',0,m.start())+1;b=s.count('\n',0,m.end())+1
  t=re.sub(r'\\(?:ol(?:fileid|import|label)|begin|end|documentclass)[^\n]*','',m[0])
  t=re.sub(r'(?m)%.*','',t)
  l=len(re.findall(r'[^\W\d_]',re.sub(r'\\[A-Za-z@]+','',t)))
  if l>=38:seq.append((a,b,t.strip(),l))
 return seq
def show(i,more=False):
 f=flag[i]
 a,b=[paragraphs(native((P(x)/f).read_text())) for x in ('trees/en','trees/ar-classical')]
 def score(k):
  m,n=a[k],b[k]
  return (n[3]+30)/(m[3]+30)
 if not a or not b:print(i,f,len(a),len(b));return
 if len(a)==len(b):l=r=min(range(len(a)),key=score)
 else:
  sims=[(v/w[3],j,k)for j,w in enumerate(a) for k,t in enumerate(b) if abs(t[0]/b[-1][1]-w[0]/a[-1][1])<.06 for v in [t[3]]]
  l,r=min(sims)[1:]if sims else(0,0)
 print(i,f, len(a),len(b))
 for q in (a[l],b[r]):
  s=' '.join(q[2].split())
  print(q[0],q[1],s if len(s)<315 or more else s[:145]+' ... '+s[-145:])
if __name__=='__main__':
 for i in range(int(sys.argv[1]),int(sys.argv[2])+1):show(i,'more'in sys.argv)
