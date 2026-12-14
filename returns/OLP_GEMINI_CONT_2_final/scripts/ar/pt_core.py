# SPDX-License-Identifier: MIT
"""Build a literal, position-checked repair list for disjoint proof-theory passages."""
from st_inspect import Y,file,E,src,after,lines
from sync_ledger import change,write,OUT
import re,collections,json
batches=collections.defaultdict(list)
def ar(i,a,b=None):return '\n'.join(after(i).splitlines()[a-1:b or a])
def en(i,a,b=None):return lines(i,a,b,E)
def add(i,lo,hi,x,y,new,reason):
 s=after(i);old=s[lo:hi];assert old and old!=new,(i,x,old[:20])
 assert not re.search(r'[\u0600-\u06ff]',new) or not re.search(r'\b(?:premise|conclusion|hence|Proof of)\b',new)
 batches[file(i)].append((lo,hi,old,new,en(i,max(1,x),y),reason,i,x,y))
def fix(i,a,b,x,y,new,reason):
 t=after(i);v=ar(i,a,b);lo=len(''.join(t.splitlines(True)[:a-1]));assert t[lo:lo+len(v)]==v
 add(i,lo,lo+len(v),x,y,new,reason)
def sub(i,a,b,x,y,old,new,reason):
 v=ar(i,a,b);assert v.count(old)==1,(i,a,v[:80],old)
 lo=len(''.join(after(i).splitlines(True)[:a-1]))+v.index(old)
 add(i,lo,lo+len(old),x,y,new,reason)
def pair(i,j,k,reason):
 e=Y[i]['en'][j];q=Y[i]['ar'][k];assert after(i)[q[3]:q[4]]==q[2]
 new=e[2]
 if r'\text{by}' in new and r'\text{بـ}' in q[2]:new=new.replace(r'\text{by}',r'\text{بـ}')
 assert not re.search(r'\\(?:text|intertext|mbox)\{[A-Za-z]{2,}',new),new
 add(i,q[3],q[4],max(1,e[1]-1),e[1]+new.count('\n')+1,new,reason)
def same(i,*why):
 for j,r in enumerate(why):
  if r:pair(i,j,j,r)
def save(tag):
 out=[]
 for f,changes in batches.items():
  t=after(f);previous=len(t)
  for l,h,o,n,e,why,i,x,y in sorted(changes,reverse=True):
   assert h<=previous and t[l:h]==o,(f,l,h,previous)
   row=change(f,t.count('\n',0,l)+1,e,o,n,why+' Accepted lines '+str(x)+'–'+str(y)+' in '+f.split('/')[-1]+'.','in_031 '+tag+' '+str(i)+' at '+str(l))
   row['offset']='' if t.count(o)==1 else l
   out.append(row);previous=l;t=t[:l]+n+t[h:]
  if t.count('{')-t.count('}')!=after(f).count('{')-after(f).count('}') or t.count('$')%2!=after(f).count('$')%2:print('Delimiter review',f)
 write(OUT/('REPAIR_'+tag+'.tsv'),out);print(tag,len(out),len(batches))
