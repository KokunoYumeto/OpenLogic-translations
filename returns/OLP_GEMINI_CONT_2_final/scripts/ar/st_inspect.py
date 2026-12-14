# SPDX-License-Identifier: MIT
"""Print Arabic comparison witnesses by gap number, with line pointers to the exact sources."""
import json,sys,collections,re,csv
from pathlib import Path as P
D=P('run/records/ar/structure')
T=P('ar_temp/structure')
E=P('trees/en')
A=P('baseline/ar')
def load(p):
 return json.loads(p.read_text())
def read(p):
 with p.open(encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,fields,rows):
 with p.open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(fields.split());w.writerows(rows)
Q=load(T/'gaps.json')
def file(i):return Q[i]['file'] if isinstance(i,int) else i
def src(i,p=A):return (p/file(i)).read_text(encoding='utf-8-sig')
def lines(i,s,k=None,p=A):return '\n'.join(src(i,p).splitlines()[s-1:k or s])
def view(i,s,k=None,p=A):
 print(i,p,file(i))
 for j,v in enumerate(lines(i,s,k,p).splitlines(),s):print(j,v)
def seg(i,e,a):
 view(i,*(e if type(e)==tuple else(e,)),E);view(i,*(a if type(a)==tuple else(a,)),A)
def show(i,limit=100,n=4):
 q=Q[i];p=q['file']
 print(i,p.split('/')[-1][:-4],q['kind'][0],*[str(len(q[tag]))+' '+' '.join(str(x[1])+':'+x[0][:limit]for x in q[tag][:n]) for tag in ('en','ar')])
if __name__=='__main__':
 for n in sys.argv[1:]:
  if '-' in n:
   a,b=map(int,n.split('-'))
   for i in range(a,b+1):show(i,75,2)
  else:show(int(n),450,500)
def batch():
 idx={(q['file'],q['kind']):i for i,q in enumerate(Q)}
 raw=load(T/'afterA/gaps.json')
 for q in raw:
  if (q['file'],q['kind'])not in idx:
   idx[q['file'],q['kind']]=len(Q)
   Q.append(q)
 return {idx[q['file'],q['kind']]:q for q in raw}
Y=batch()
cache={}
def after(i):
 f=file(i)
 if f not in cache:
  s=src(f)
  for r in read(D.parent/'sync/REPAIR_A.tsv'):
   if r['file']==f:
    old,new=map(json.loads,(r['before'],r['after']))
    assert s.count(old)==1
    s=s.replace(old,new)
  cache[f]=s
 return cache[f]
def ctx(i,e,a):
 def getlines(t,s):
  if type(s)==int:s=(s,s)
  for n,v in enumerate(t.splitlines()[s[0]-1:s[1]],s[0]):print(n,v)
 print(i,file(i));getlines(src(i,E),e);getlines(after(i),a)
def inspect(*I,n=2,c=50):
 for i in I:
  if i not in Y:continue
  q=Y[i];p=q['file']
  print(i,p.split('/')[-1][:-4],q['kind'][0],*[str(len(q[tag]))+' '+' '.join(str(x[1])+':'+x[0][:c]for x in q[tag][:n]) for tag in ('en','ar')])
