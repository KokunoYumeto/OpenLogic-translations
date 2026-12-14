# SPDX-License-Identifier: MIT
"""Bind every November row to its current English and Modern Standard Arabic passages."""
from sync_match import *
from sync_direct import direct
import sync_low1,sync_low2,sync_repeat2,sync_refine
for pkg in [sync_low1,sync_low2,sync_repeat2,sync_refine]:
 assert not set(direct)&set(pkg.direct)
 direct.update(pkg.direct)
custom=u|{int(x['row']):x for x in read(OUT/'U_more.tsv')}
assert len(custom)==205 and not set(direct)&set(custom)
def quoted(s):return json.dumps(s,ensure_ascii=False)
def match(i):
 r=rows[i-1];f=r['path'];e=len(readfile(EN/f).splitlines());a=len(readfile(W/f).splitlines())
 if i in custom:
  v=custom[i];assert v['file']==f
  (x,y),(p,q),reason=span(v['english_lines']),span(v['arabic_lines']),v['reason']
  kind='direct November check'
 elif i in direct:
  x,y,reason=direct[i]
  p=max(1,en2ar(f,x,W)-2);q=min(a,en2ar(f,y,W)+2)
  kind='individual passage'
 else:
  loc,o,t1,t2,ks=locate(i)
  score,key,lo,hi,reason=o[0]
  w=g[key]
  p,q=aspan(w)
  x,y=max(1,lo-2),min(e,hi+2)
  if loc:
   for l,m in loc:
    if max(l-hi,lo-m)<=6:
     x=min(x,max(l-2,1));y=max(y,min(e,m+2))
   kind='localized edit'
  else:
   kind='accepted change' if key.startswith('A') else 'independent proposal comparison'
  p=max(1,min(p,en2ar(f,x,W)-1));q=min(a,max(q,en2ar(f,y,W)+1))
  if lo<=4 and hi<=4:x,y,p,q=1,4,1,4
  if not (lo<=y and x<=hi):raise ValueError((i,key,x,y,lo,hi))
  if w['file']!=f:raise ValueError(i)
 assert 0<x<=y<=e and 0<p<=q<=a,(i,f,x,y,e,p,q,a)
 refs=[k for l,m,k,*z in idx[f]if l<=y and m>=x]
 return x,y,p,q,reason,kind,refs
def make():
 result=[];passages=[];unclear=[];high=[];seen={};suspect=[]
 for i,r in enumerate(rows,1):
  f=r['path'];t=tri[i]
  x,y,p,q,why,kind,refs=match(i)
  en=block(EN,f,x,y);ar=block(W,f,p,q)
  assert en.strip() and ar.strip() and why,(i,f)
  current=norm(readfile(W/f))
  a,b=[ss(split(r[k]),current)for k in ('old','new')]
  tag=t['triage']
  state='accepted source'
  if tag=='ACCEPTED_COMMENT':
   assert all(norm(v) in norm(readfile(EN/f)) for v in split(r['new'])),i
   state='accepted comment'
  elif i in (691,1549,1550,1556,1557,1560,1561,1562,1563):state='accepted reading with local typesetting'
  if i in custom:state=custom[i]['decision']
  k=dict(row=i,file=f,english_lines=f'{x}-{y}',arabic_lines=f'{p}-{q}')
  v=dict(**k,change_id=r['change_id'],status=r['status'],triage=tag,in_EN=t['in_EN'],final_old=f'{a:.5f}',final_new=f'{b:.5f}',decision=state,anchor=kind,related_hunks=' '.join(refs),reason=why)
  if why in seen:print('Repeated',seen[why],i,why[:100])
  seen[why]=i
  result.append(v)
  passages.append(dict(**k,english=quoted(en),arabic=quoted(ar)))
  if tag=='UNCLEAR':unclear.append(v)
  if r['status']=='applied' and b>=.55 and b>a+.10 and tag!='ACCEPTED_COMMENT':
   high.append(v)
   if not (t['in_EN'] or i in custom or i in direct):suspect.append(i)
  if i not in custom and i not in direct and not refs:suspect.append(i)
 print('Arabic decisions',len(result),'distinct reasons',len(seen),'individual',len(direct)+len(custom),'UNCLEAR',len(unclear),'residual',len(high),'unbound',suspect)
 assert not suspect and len(unclear)==79 and all(v['anchor']=='direct November check' for v in unclear)
 assert len(seen)==len(passages)==len(result)==1565
 for name,records in [('PROPAGATION',result),('PASSAGES',passages),('UNCLEAR',unclear),('RESIDUAL_TEXT',high)]:
  write(OUT/(name+'.tsv'),records)
if __name__=='__main__':make()
