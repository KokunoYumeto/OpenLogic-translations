# SPDX-License-Identifier: MIT
"""Arabic local fragment recovery, staged in memory against recorded A. Never write a source file."""
from st_inspect import *
import st_audit as au
import st_nested as nest
from functools import lru_cache
ed=[];interpret={}
def el(i,e):return lines(i,*(e if type(e)==tuple else(e,)),p=E)
def ar(i,l):
 s,k=l if type(l)==tuple else(l,l)
 return '\n'.join(after(i).splitlines()[s-1:k])
def off(i,l):return sum(len(x)+1 for x in after(i).splitlines()[:l-1])
def push(i,u,v,e,z,why,kind='passage differs from accepted English'):
 t=after(i)
 en=el(i,e)
 assert z!=t[u:v] and t[u:v] and z.strip() and en,(i,e,z)
 ed.append((file(i),i,u,v,en,z,why,kind,e))
def rp(i,l,e,z,why):
 x,y=l if type(l)==tuple else(l,l)
 push(i,off(i,x),off(i,y+1)-1,e,z,why)
def sub(i,l,e,old,z,why):
 g=ar(i,l)
 assert g.count(old)==1,(i,l,old,g)
 x=off(i,l[0] if type(l)==tuple else l)+g.index(old)
 if not z:
  rp(i,l,e,g.replace(old,z),why);return
 push(i,x,x+len(old),e,z,why)
def cut(i,l,e,why):
 x,y=l if type(l)==tuple else(l,l)
 r=ar(i,x-1)
 if r.strip():rp(i,(x-1,y),e,r,why)
 else:rp(i,(x,y+1),e,ar(i,y+1),why)
def frm(i,*reasons):
 q=Y[i];assert len(reasons)<=min(len(q['en']),len(q['ar'])),i
 for j,(x,y,why) in enumerate(zip(q['en'],q['ar'],reasons)):
  if not why:continue
  assert not re.search(r'\\(?:mbox|intertext|text|textrm|emph)\s*\{',x[2]),(i,j,x[2])
  assert after(i)[y[3]:y[4]]==y[2]
  push(i,y[3],y[4],(x[1],x[1]+x[2].count('\n')),x[2],why,'formula differs from accepted English')
def same(i,why):interpret[file(i),Q[i]['kind']]=why
def emit(suffix='',batch='ST-'):
 rows=[];current={};resid=[]
 for k,(f,i,u,v,en,z,why,kind,e) in enumerate(sorted(ed,key=lambda r:(r[0],-r[2])),1):
  prev=current.get(f,after(i));s,t=u,v
  assert prev[u:v]==after(i)[u:v],(i,e,u,v,prev[u:v])
  while prev.count(prev[s:t])!=1:
   s=prev.rfind('\n',0,max(0,s-1))+1
   t=prev.find('\n',t+1)
   if t<0:t=len(prev)
  before=prev[s:t];post=prev[s:u]+z+prev[v:t]
  row=['ar',f,prev[:s].count('\n')+1,*[json.dumps(v,ensure_ascii=False)for v in [en,before,post]],kind,why,batch+str(k).zfill(4)+' EN '+(str(e)if type(e)==int else str(e[0])+'-'+str(e[1]))]
  rows.append(row);current[f]=prev.replace(before,post)
 for f,t in current.items():
  e=src(f,E)
  assert t.count('{')-t.count('}')==after(f).count('{')-after(f).count('}'),f
  assert t.count('$')%2==after(f).count('$')%2,f
  for label,r,fn in [('formula',au.formulas.MATH_SEG,au.nmath),('ref',au.reference,au.norm),('label',au.label,au.norm),('nested',None,None)]:
   a,b=[au.extract(s,r,fn) if r else nest.math(s)for s in (e,t)]
   x,y=au.compare(a,b)
   if (x or y)and (f,label) not in interpret:resid.append((f,label,len(x),len(y),*[[(a[1],a[0][:35])for a in l[:3]]for l in (x,y)]))
 print('Staged',len(rows),'edits in',len(current),'files.',len(interpret),'readings.',len(resid),'residuals',flush=True)
 for g in resid:print(*g)
 write(D/('REPAIR'+suffix+'.tsv'),'edition file line english before after case reason hunk',rows)
 write(D/('INTERPRETATIONS'+suffix+'.tsv'),'file test reason',[(f,k,v)for(f,k),v in interpret.items()])
if __name__=='__main__':
 exec((P(__file__).parent/"st_batch.py").read_text().split("from st_repair import *")[1])
 emit()
